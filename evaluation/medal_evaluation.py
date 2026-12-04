import csv
from pathlib import Path
from collections import Counter
import json

total=0
invalid=0
labels=Counter()
examples=[]
with open('data/medal_test.csv',encoding='utf-8',newline='') as f:
 r=csv.DictReader(f)
 for row in r:
  total+=1
  words=row['TEXT'].split()
  try:
   p=int(row['LOCATION'])
   abbreviation=words[p]
  except (ValueError,IndexError,KeyError):
   invalid+=1
   continue
  labels[row['LABEL'].strip().lower()]+=1
  if len(examples)<20: examples.append({'abbreviation':abbreviation,'expected':row['LABEL'],'location':p})
result={'total_records':total,'valid_records':total-invalid,'invalid_locations':invalid,'unique_labels':len(labels),'accuracy':'Not calculated - extraction validation only','examples':examples}
Path('evaluation/medal_results.json').write_text(json.dumps(result,indent=4),encoding='utf-8')
print('Total:',total)
print('Valid:',total-invalid)
print('Invalid:',invalid)
print('Unique labels:',len(labels))
print('Saved: evaluation/medal_results.json')
