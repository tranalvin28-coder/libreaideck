import json,sys,re
root=sys.argv[1]; new=json.load(open(sys.argv[2]))
files={"how-much-disk-space-does-ollama-take":"src/data/guides2026.ts"}
for slug,entry in new.items():
    f=root+"/"+files.get(slug,"src/data/guidesErrors2026.ts")
    s=open(f).read()
    i=s.index(f'slug: "{slug}"')
    a=s.rindex("\n  {",0,i)+3
    b=s.index("\n  }",i)+4
    body=json.dumps(entry,indent=2,ensure_ascii=False)
    body="\n".join(("  "+l if k else l) for k,l in enumerate(body.split("\n")))
    s=s[:a]+body+s[b:]
    open(f,"w").write(s); print("patched",slug,f)
