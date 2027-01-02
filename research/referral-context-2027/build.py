from pathlib import Path
import csv, html, collections, json
P=Path(__file__).resolve().parent
DATE='2027-01-02'
# One manually coded rule per official institutional page and matched specialty.
rows=[
('MAY','Mayo Clinic','general','Common appointment questions > Cost and insurance > referral','General appointment requests','No physician referral generally needed; insurer requirements may apply.','general_permissive','https://www.mayoclinic.org/appointments/faq'),
('MAY','Mayo Clinic','specialty','Integrative Medicine and Health > Request an appointment > Rochester, Minnesota','Physician consultation in integrative medicine, Rochester MN','The consultation is limited to existing Mayo patients and requires referral from a Mayo physician or another healthcare professional.','specialty_prerequisite','https://www.mayoclinic.org/departments-centers/integrative-medicine-health/sections/request-appointment/ptc-20464804'),
('CLE','Cleveland Clinic','general','Costs and Payment: What To Expect Before Your Visit > Before Your Appointment > Referrals','General billing guidance','Institutional referral not generally needed; insurer may require one for coverage.','general_permissive','https://my.clevelandclinic.org/patients/billing-finance/billing-checklist'),
('CLE','Cleveland Clinic','specialty','Genomic Medicine Institute > Appointments > Locations & Scheduling > Scheduling an appointment','Clinical genetics appointment','Patients must secure a physician referral before requesting an appointment. External referring physicians can submit the referral by fax or phone; scheduling follows submission.','specialty_prerequisite','https://my.clevelandclinic.org/departments/genomics/appointments-locations'),
('STA','Stanford Health Care','general','Become a Patient > Specialty Care','Specialty care generally','Direct appointments are possible for many specialties; some require referral and the team can help.','general_permissive','https://stanfordhealthcare.org/for-patients-visitors/how-to-become-a-patient.html'),
('STA','Stanford Health Care','specialty','Locations > DigitalDerm Mole Mapping','DigitalDerm mole mapping, Redwood City CA','A physician referral is mandatory; the referring doctor sends a fax, and the service contacts the patient to schedule.','specialty_prerequisite','https://stanfordhealthcare.org/content/shc/en-tools/maps/programs-services/digitalderm-mole-mapping.html'),
('JHM','Johns Hopkins Medicine','supplement','Aortic Center at Johns Hopkins: What to Expect > Appointment Scheduling','Aortic Center consultation','A written referral letter is not required to arrange the appointment, but a referral to a cardiac or vascular surgeon must have occurred within the preceding 12 months.','letter_not_required_prior_referral_required','https://www.hopkinsmedicine.org/heart-vascular-institute/cardiac-surgery/aortic-center/what-to-expect')
]
fields=['pair_id','institution','scope','heading_path_editorial','service_scope','rule_paraphrase','code','official_url','review_date']
def write():
 with (P/'referral-context.csv').open('w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow(fields);w.writerows([(*r,DATE) for r in rows])
def test():
 with (P/'referral-context.csv').open(encoding='utf8',newline='') as f:r=list(csv.DictReader(f))
 matched=collections.defaultdict(dict)
 for x in r:
  assert x['official_url'].startswith('https://')
  assert x['review_date']==DATE
  if x['scope']!='supplement':
   assert x['scope'] not in matched[x['pair_id']]
   matched[x['pair_id']][x['scope']]=x['code']
 assert len(matched)==3
 assert all(set(x)=={'general','specialty'} for x in matched.values())
 strict=sum(x['general']=='general_permissive' and x['specialty']=='specialty_prerequisite' for x in matched.values())
 supplement=[x for x in r if x['scope']=='supplement']
 assert len(r)==7 and len(supplement)==1 and strict==3
 return {'matched_pairs':len(matched),'selected_stricter_specialty_pairs':strict,'supplementary_examples':len(supplement),'official_page_rows':len(r)}
if __name__=='__main__':
 write(); print(json.dumps(test(),indent=2))
