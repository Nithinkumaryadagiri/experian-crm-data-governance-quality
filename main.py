import re
def validate(r):
    e=[]
    if not r.get('account_id'): e.append('missing_id')
    if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$',r.get('email','')): e.append('bad_email')
    if r.get('country') not in ('BG','FR','GB','US'): e.append('bad_country')
    if r.get('revenue',-1)<0: e.append('bad_revenue')
    return e
def audit(records):
    bad=[{'id':r.get('account_id'),'errors':validate(r)} for r in records if validate(r)]
    return {'total':len(records),'valid':len(records)-len(bad),'invalid':len(bad),'exceptions':bad,'quality_rate':round((len(records)-len(bad))/len(records),3) if records else 0}
if __name__=='__main__':
    print(audit([{'account_id':'A1','email':'a@b.com','country':'BG','revenue':10},{'account_id':'','email':'bad','country':'XX','revenue':-1}]))
