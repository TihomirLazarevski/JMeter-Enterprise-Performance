import csv,json,math,argparse,html
from pathlib import Path

def summarize(rows):
 if not rows: raise ValueError('Empty JTL')
 times=sorted(int(r['elapsed']) for r in rows)
 def pct(q): return times[math.ceil(len(times)*q)-1]
 span=max(int(r['timeStamp'])+int(r['elapsed']) for r in rows)-min(int(r['timeStamp']) for r in rows)
 return {'samples':len(rows),'p50_ms':pct(.5),'p95_ms':pct(.95),'p99_ms':pct(.99),'mean_ms':sum(times)/len(times),'error_pct':100*sum(r['success'].lower()!='true' for r in rows)/len(rows),'requests_per_second':len(rows)*1000/max(span,1)}
def gates(m): return {'p95':m['p95_ms']<=250,'p99':m['p99_ms']<=500,'errors':m['error_pct']<=1}
def main():
 a=argparse.ArgumentParser();a.add_argument('jtl');a.add_argument('--baseline');args=a.parse_args();p=Path(args.jtl)
 with p.open(newline='') as f: rows=list(csv.DictReader(f))
 m=summarize(rows); result={'metrics':m,'gates':gates(m),'endpoints':{label:summarize([r for r in rows if r['label']==label]) for label in sorted({r['label'] for r in rows})}}
 if args.baseline:
  old=json.loads(Path(args.baseline).read_text())['metrics'];result['delta_p95_ms']=m['p95_ms']-old['p95_ms']
 out=p.parent/'summary.json';out.write_text(json.dumps(result,indent=2));(p.parent/'summary.html').write_text('<!doctype html><meta charset=utf-8><title>Performance report</title><style>body{font:16px system-ui;background:#101827;color:#eee;padding:40px}pre{background:#203047;padding:24px}</style><h1>Performance Engineering Report</h1><pre>'+html.escape(json.dumps(result,indent=2))+'</pre>');print(json.dumps(result,indent=2));return 0 if all(result['gates'].values()) else 1
if __name__=='__main__': raise SystemExit(main())
