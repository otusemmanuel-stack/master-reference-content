import json,re,glob,collections,sys
A='/mnt/user-data/uploads/masterreferencenative'
import os
blob=''
for f in glob.glob(A+'/**/*',recursive=True):
    if os.path.isfile(f) and f.endswith(('.json','.xml','.txt')) and ('fr' in f.lower()): 
        try: blob+=open(f,encoding='utf8').read()
        except: pass
print(len(blob))
for t in ['garment du temple','garments','sous-vêtement du temple','sous-vêtements du temple','vêtement du temple','Collège des douze apôtres','Collège des Douze','collège des douze','Épiscopat président','recommandation à l’usage du temple','recommandation du temple','clés de la prêtrise','clefs de la prêtrise','royaume téleste','royaume télestiel','Prêtrise de Melchisédek','prêtrise de Melchisédek','préordonné','monde des esprits','prison des esprits','âge de responsabilité','âge de la responsabilité','réunion de Sainte-Cène','Sainte-Cène','sainte-cène','Primaire','soixante-dix','Soixante-dix','Divinité','libre arbitre','Fils unique','Expiation','résurrection','Résurrection','Énoch','Hénoc','Parole de Sagesse','mis à part','relevé','Lumière du Christ','lumière du Christ','loi de chasteté','Jéricho','Elohim','Élohim','grand prêtre','souverain sacrificateur','enfants d’esprit','pieu','paroisse','Méridien','histoire familiale','accompagné','service pastoral','compagnon constant']:
    print(t,blob.count(t)+ (blob.count(t.replace('’',"'")) if '’' in t else 0),end=' | ')
