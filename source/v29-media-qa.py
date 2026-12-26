"""Verify existing local media files and caption timing without rendering or
re-encoding any asset. Requires ffprobe and ffmpeg."""
from pathlib import Path
import json,subprocess,re
root=Path(__file__).resolve().parents[1]
media=root/'assets/media'
results=[]
for f in sorted(media.iterdir()):
 if f.suffix not in {'.mp4','.webm'}:continue
 out=subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-show_entries','stream=codec_type,codec_name,width,height','-of','json',str(f)],text=True)
 data=json.loads(out);duration=float(data['format']['duration'])
 assert any(x['codec_type']=='video' and x['width']>=1280 and x['height']>=720 for x in data['streams'])
 dec=subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(f),'-f','null','-'],capture_output=True,text=True)
 assert dec.returncode==0,(f,dec.stderr)
 caption=[]
 base='brand' if 'brand' in f.stem else 'signal'
 def time(s):
  h,m,v=s.split(':');return int(h)*3600+int(m)*60+float(v)
 for lang in ['en','ja']:
  track=media/f'{base}-{lang}.vtt'
  text=track.read_text()
  assert text.startswith('WEBVTT')
  cues=re.findall(r'([0-9:.]+) --> ([0-9:.]+)',text)
  prev=0.
  for a,b in cues:
   start,end=time(a),time(b)
   assert start>=prev and end>start and end<=duration+.05
   prev=end
  assert cues and abs(prev-duration)<.1
  caption.append({'track':track.name,'cues':len(cues),'end_seconds':prev})
 results.append({'file':f.name,'duration_seconds':duration,'streams':data['streams'],'decode':'PASS','captions':caption})
res={'status':'PASS','files':len(results),'media':results,'scope':'Local media codec metadata, full decode to null and caption file timing. No playback UI or external media claims.'}
(root/'docs/v29-media-qa.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({'status':'PASS','file_count':len(results),'duration_seconds':[x['duration_seconds'] for x in results]}))
