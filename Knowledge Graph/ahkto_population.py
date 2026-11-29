"""Convert AHKTO population workbook into a single case ABox Turtle file.
Usage: python ahkto_population.py workbook.xlsx ontology.owl --output SanBarnabaKG.ttl
Dependencies: pip install openpyxl rdflib
No network access or changes to the input workbook/ontology. See generated report.
"""
import argparse
from collections import Counter
from pathlib import Path
from urllib.parse import quote, urlsplit
import re
from openpyxl import load_workbook
from rdflib import Graph, Namespace, URIRef, Literal, RDF, RDFS, OWL, BNode, DCTERMS
from rdflib.collection import Collection
from rdflib.compare import isomorphic

AH = Namespace('https://w3id.org/ahkto/')
CRM = Namespace('http://www.cidoc-crm.org/cidoc-crm/')
PREFIX = {'ahkto': AH, 'crm': CRM, 'rdfs': RDFS, 'rdf': RDF, 'owl': OWL, 'dcterms': DCTERMS}

def text(value):
    return '' if value is None else str(value).strip()

def expand(value, default=AH):
    if value.startswith(('https://','http://','urn:')):
        return URIRef(value)
    if ':' in value:
        prefix, local = value.split(':',1)
        if prefix not in PREFIX or not local:
            raise ValueError(f'Unknown prefix: {value}')
        return URIRef(str(PREFIX[prefix])+local)
    return URIRef(str(default)+value)

def local(node):
    return str(node).rsplit('/',1)[-1].rsplit('#',1)[-1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workbook',type=Path)
    parser.add_argument('ontology',type=Path)
    parser.add_argument('--namespace',default='https://w3id.org/ahkto/data/sanbarnaba/')
    parser.add_argument('--output',type=Path,default=Path('SanBarnabaKG.ttl'))
    parser.add_argument('--resource-root',type=Path,help='Optional local root for checking relative paths (default: workbook folder)')
    args=parser.parse_args()
    if not args.namespace.endswith('/'):
        parser.error('namespace must end with /')
    SB=Namespace(args.namespace)
    schema=Graph().parse(args.ontology)
    g=Graph()
    for prefix, ns in {**PREFIX,'sb':SB}.items(): g.bind(prefix,ns)
    wb=load_workbook(args.workbook,data_only=True)
    errors=[]; warnings=[]; decisions=[]
    classes=set(schema.subjects(RDF.type,OWL.Class)); properties=set(schema.subjects(RDF.type,OWL.ObjectProperty)); data_properties=set(schema.subjects(RDF.type,OWL.DatatypeProperty))
    # CRM 7.1.3 E22 and E25 are subclasses of E24; these axioms are not imported locally.
    # CRM local names contain hyphens; use exact IRIs.
    extra_parents={c:CRM['E24_Physical_Human-Made_Thing'] for c in (CRM['E22_Human-Made_Object'],CRM['E25_Human-Made_Feature'])}
    def ancestors(c, seen=None):
        seen=set() if seen is None else seen
        if c in seen:return seen
        seen.add(c)
        for p in schema.objects(c,RDFS.subClassOf):
            if isinstance(p,URIRef): ancestors(p,seen)
        if c in extra_parents: ancestors(extra_parents[c],seen)
        return seen
    def matches(types,target):
        if isinstance(target,BNode):
            union=schema.value(target,OWL.unionOf)
            inter=schema.value(target,OWL.intersectionOf)
            if union:return any(matches(types,c) for c in Collection(schema,union))
            if inter:return all(matches(types,c) for c in Collection(schema,inter))
            return None
        return any(target in ancestors(c) for c in types)
    def check_types(where,p,s_types,o_types):
        for side,types,rule in [('domain',s_types,RDFS.domain),('range',o_types,RDFS.range)]:
            for target in schema.objects(p,rule):
                result=matches(types,target)
                if result is not True:
                    warnings.append(f'{where}: {local(p)} {side} not established by explicit type hierarchy ({", ".join(map(local,types))}); review. This is not an OWL inconsistency test.')
    def rows(sheet,required,optional=()):
        ws=wb[sheet]; heads={text(c.value):i for i,c in enumerate(ws[1]) if c.value is not None}
        missing=set(required)-set(heads)
        if missing: raise ValueError(f'{sheet}: missing columns {missing}')
        for n,row in enumerate(ws.iter_rows(min_row=2,values_only=True),2):
            record={k:text(row[heads[k]]) for k in (*required,*optional) if k in heads}
            if any(record[k] for k in required):
                if any(not record[k] for k in required):
                    errors.append(f'{sheet} row {n}: missing required value(s)'); continue
                yield n,record
    entities={}; etypes={}; relcounts=Counter(); resource_classes=Counter(); entity_classes=Counter(); resource_nodes={}; type_nodes={}; resource_links=set(); relationships=set(); folder_count=0; missing_paths=set(); local_paths=set()
    # Reject collisions between distinct source records instead of appending hashes.
    iri_owners={}
    def claim(node, owner, where):
        previous=iri_owners.get(node)
        if previous is not None and previous != owner:
            errors.append(f'{where}: IRI collision for {node}: {previous!r} vs {owner!r}')
            return False
        if (node, None, None) in schema:
            errors.append(f'{where}: generated IRI already exists in ontology: {node}')
            return False
        iri_owners[node]=owner
        return True
    def named(node, cls, label):
        g.add((node,RDF.type,OWL.NamedIndividual)); g.add((node,RDF.type,cls)); g.add((node,RDFS.label,Literal(label)))
    for n,r in rows('Entities',('ComponentID','Class')):
        cid=r['ComponentID']; cls=expand(r['Class'])
        if cid in entities: errors.append(f'Entities row {n}: duplicate ComponentID {cid}'); continue
        if cls not in classes: errors.append(f'Entities row {n}: unknown class {cls}'); continue
        node=SB[quote(cid,safe='')]; ident=SB['identifier/'+quote(cid,safe='')]
        if not claim(node,('entity',cid),f'Entities row {n}') or not claim(ident,('identifier',cid),f'Entities row {n}'): continue
        entities[cid]=node; etypes[cid]=cls; entity_classes[local(cls)]+=1
        named(node,cls,cid); named(ident,AH.ComponentID,cid)
        g.add((ident,CRM.P190_has_symbolic_content,Literal(cid)))
        g.add((node,AH.hasComponentID,ident))
        check_types(f'Entities row {n}',AH.hasComponentID,[cls],[AH.ComponentID])
    type_predicates={AH.hasVaultType: AH.VaultType, AH.hasDomeType: AH.DomeType,
                     AH.hasConstructionTechnique: AH.ConstructionTechnique}
    for n,r in rows('Relationships',('SubjectID','Predicate','ObjectValue'),('ObjectType','DatatypeOrLanguage')):
        sid,pred,value=(r[k] for k in ('SubjectID','Predicate','ObjectValue'))
        kind=r.get('ObjectType','')
        where=f'Relationships row {n}'
        if sid not in entities: errors.append(f'{where}: unknown subject {sid}'); continue
        p=expand(pred); st=[etypes[sid]]; ot=[]
        if not kind:
            if p in data_properties: kind='Literal'
            elif value in entities: kind='EntityID'
            elif value.startswith(('http://','https://','urn:')) or ':' in value or p in type_predicates: kind='IRI'
            else: errors.append(f'{where}: cannot resolve object {value}; use a known ComponentID, IRI, or supported type label.'); continue
        if kind=='EntityID':
            if value not in entities: errors.append(f'{where}: unknown object {value}'); continue
            obj=entities[value]; ot=[etypes[value]]
        elif kind=='IRI':
            if value.startswith(('http://','https://','urn:')) or ':' in value:
                obj=expand(value)
                ot=[c for c in schema.objects(obj,RDF.type) if c in classes]
                if not ot: errors.append(f'{where}: IRI not a typed individual in local ontology: {obj}'); continue
            elif p in type_predicates:
                cls=type_predicates[p]
                # The workbook supplies a label, not a URI. Mint an explicit case type individual.
                # Readable PascalCase name; fail if distinct labels collapse to one IRI.
                words=re.findall(r'[^\W_]+',value)
                slug=''.join(w[0].upper()+w[1:] for w in words)
                if not slug:
                    errors.append(f'{where}: type label has no usable IRI characters: {value!r}'); continue
                obj=SB['type/'+local(cls)+'/'+quote(slug,safe='')]
                if not claim(obj,('type',cls,value),where): continue
                if (cls,value) not in type_nodes:
                    named(obj,cls,value); type_nodes[cls,value]=obj
                    decisions.append(f'{where}: minted {local(cls)} individual {obj} for label "{value}".')
                ot=[cls]
            else: errors.append(f'{where}: IRI value is not a full or prefixed IRI: {value}'); continue
        elif kind=='Literal':
            dt=r.get('DatatypeOrLanguage','')
            obj=Literal(value,lang=dt[1:]) if dt.startswith('@') else Literal(value,datatype=expand(dt)) if dt else Literal(value)
        else: errors.append(f'{where}: unsupported ObjectType {kind}'); continue
        if isinstance(obj,Literal):
            if p not in data_properties: errors.append(f'{where}: literal used with non-datatype property {p}'); continue
        else:
            if p not in properties: errors.append(f'{where}: unknown object property {p}'); continue
            check_types(where,p,st,ot)
        triple=(entities[sid],p,obj)
        if triple in relationships: warnings.append(f'{where}: duplicate assertion (RDF deduplicates it).')
        relationships.add(triple); g.add(triple); relcounts[local(p)]+=1
    for n,r in rows('Resources',('ComponentID','ResourceClass','FileLocation')):
        cid,path=r['ComponentID'],r['FileLocation']; cls=expand(r['ResourceClass']); where=f'Resources row {n}'
        if cid not in entities: errors.append(f'{where}: unknown ComponentID {cid}'); continue
        if cls not in classes or CRM.E73_Information_Object not in ancestors(cls): errors.append(f'{where}: not an information resource class: {cls}'); continue
        # Keep the original path spelling, normalize Windows separators only for identity.
        key=path.replace('\\','/')
        if key in resource_nodes and resource_nodes[key][1]!=cls:
            errors.append(f'{where}: same path has inconsistent ResourceClass: {path}'); continue
        # Use the full relative path, not just its filename. Do not duplicate resources/.
        # External URLs have a separate, percent-encoded representation.
        if key.startswith(('http://','https://','urn:')):
            resource_suffix='resources/url/'+quote(key,safe='')
        elif key.startswith('/') or re.match(r'^[A-Za-z]:',key) or any(p in ('.','..','') for p in key.rstrip('/').split('/')):
            errors.append(f'{where}: expected a portable relative path or supported URL: {key!r}'); continue
        else:
            resource_suffix=quote(key if key.startswith('resources/') else 'resources/'+key,safe='/')
        node=SB[resource_suffix]
        if not claim(node,('resource',key),where): continue
        if key not in resource_nodes:
            resource_nodes[key]=(node,cls); resource_classes[local(cls)]+=1
            named(node,cls,key.rstrip('/').rsplit('/',1)[-1])
            g.add((node,DCTERMS.identifier,Literal(key)))
            if key.endswith('/'):
                folder_count+=1
                warnings.append(f'{where}: directory, not an individual file: {key}. Kept the supplied class provisionally; enumerate files before claiming per-photo retrieval.')
                g.add((node,RDFS.comment,Literal('Provisional directory-level resource reference; individual files have not been enumerated.',lang='en')))
            if not urlsplit(key).scheme:
                local_paths.add(key)
                if not ((args.resource_root or args.workbook.parent)/key).exists(): missing_paths.add(key)
        check_types(where,AH.hasInformationResource,[etypes[cid]],[cls])
        triple=(entities[cid],AH.hasInformationResource,node); g.add(triple); resource_links.add(triple)
    # Report entities without a supplied relationship to other case entities; never invent links.
    case_entity_nodes=set(entities.values())
    linked_nodes=set()
    for subj, pred, obj in relationships:
        if subj in case_entity_nodes and obj in case_entity_nodes:
            linked_nodes.update((subj,obj))
    unlinked=sorted(cid for cid,node in entities.items() if node not in linked_nodes)
    if unlinked:
        warnings.append('No explicit relationship to another architectural/spatial entity for: '+', '.join(unlinked)+'. Resource and identifier links may still exist. Review intended decomposition; no relationships were invented.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    report=args.output.with_suffix('.validation.md')
    lines=['# AHKTO population report', '',f'Inputs: `{args.workbook.name}` and `{args.ontology.name}`.',f'Case namespace: `{args.namespace}`.','', '## Counts', '', '| Item | Count |','|---|---:|']
    for k,v in [('Architectural/building/space entities',len(entities)),('ComponentID identifier nodes',len(entities)),('Relationship assertions (distinct)',len(relationships)),('New type individuals',len(type_nodes)),('Information resource nodes',len(resource_nodes)),('Component–resource links',len(resource_links)),('Directory-level resource references',folder_count),('Named individuals in ABox',len(set(g.subjects(RDF.type,OWL.NamedIndividual)))),('Explicit RDF triples (no inference)',len(g)),('Entities without entity-to-entity links',len(unlinked)),('Errors',len(errors)),('Warnings (excluding missing local files)',len(warnings)),('Relative paths not found under checked root',len(missing_paths)),('Generated IRI identities',len(iri_owners))]: lines.append(f'| {k} | {v} |')
    for name,c in [('Entity classes',entity_classes),('Relationship predicates (input rows)',relcounts),('Resource classes',resource_classes)]:
        lines+=['',f'## {name}','']+[f'- {k}: {v}' for k,v in sorted(c.items())]
    lines+=['','## Mapping decisions','', '- All three worksheets are combined into one ABox. The schema is not copied into the TTL.', '- Entity IRIs are case namespace + percent-encoded ComponentID (spaces preserved as %20). Identifier nodes use `identifier/` and carry `crm:P190_has_symbolic_content` and `rdfs:label`.', '- `dcterms:identifier` records the relative file locator as a literal, not a dereferenceable public URL. Resource IRIs retain the full relative path with forward slashes, under `resources/` (no duplicate prefix). Special characters are percent-encoded; external URLs are encoded under `resources/url/`. No hashes are used. Moving a file changes its generated IRI unless an external mapping is maintained.', '- Each resource directory row retains its supplied class provisionally; this is not evidence that a directory is one photograph.', '- Only explicit assertions are emitted; inverse/transitive/symmetric inference is left to the triplestore. No new ontology classes/properties are added.', '- If ObjectType is absent or blank, the converter determines it using the declared predicate and known entity IDs, IRI syntax, and supported type-label predicates. Unresolved values are rejected.', '- Plain type labels for vault/dome/construction technique are represented as local typed individuals, not new classes. Identical class/label pairs share an IRI. Type names use PascalCase without hashes. Distinct input records that generate the same IRI are rejected instead of silently merged. Existing entity and identifier IRIs are retained.']+[f'- {x}' for x in decisions]
    lines+=['','## Errors','']+([f'- {x}' for x in errors] or ['None.'])
    lines+=['','## Warnings','']+([f'- {x}' for x in warnings] or ['None.'])
    lines+=['','## File access','',f'Checked relative paths under `{args.resource_root or args.workbook.parent}`; {len(missing_paths)} of {len(local_paths)} were not found. Resources are not embedded. Public URLs, file contents, and per-photo access are not validated.']+[f'- `{x}`' for x in sorted(missing_paths)]
    lines+=['','## Validation scope','', 'Checks local class and property declarations, referenced IDs, explicit domain/range compatibility (including named superclasses and union expressions), and RDF serialization round-trip. Includes the CRM E22→E24 and E25→E24 relationships from CRM 7.1.3; does not load all imported CRM axioms, perform OWL consistency reasoning, apply SHACL shapes, or validate architectural facts. The workbook includes interior spaces and vault/dome entities in addition to the west façade; all supplied records are retained.']
    if not errors:
        g.serialize(destination=str(args.output),format='turtle')
        assert isomorphic(g,Graph().parse(args.output,format='turtle')), 'RDF round-trip mismatch'
        lines+=['','RDF Turtle round-trip: PASS.']
    report.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'{len(entities)} entities, {len(relationships)} relationships, {len(resource_nodes)} resources, {len(g)} triples; errors={len(errors)}, warnings={len(warnings)}. Report: {report}')
    if errors: raise SystemExit('Validation errors: no new TTL generated. See report.')

if __name__=='__main__': main()
