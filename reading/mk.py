import json
C='(uterine cervical neoplasms[mh] OR cervical cancer[tiab] OR cervix cancer[tiab] OR cervical carcinoma[tiab] OR cancer of the cervix[tiab] OR carcinoma of the cervix[tiab])'
R='(randomized controlled trial[pt] OR clinical trial, phase iii[pt] OR meta-analysis[pt] OR randomized[ti] OR randomised[ti] OR meta-analysis[ti] OR network meta-analysis[ti]) NOT (prevention protocol[ti]) NOT (animals[mh] NOT humans[mh])'
s={
"rt":f"{C} AND {R} AND (radiotherapy[mh] OR radiotherapy[tiab] OR radiation[tiab] OR irradiation[tiab] OR chemoradi*[tiab] OR brachytherapy[tiab] OR chemoradiotherapy[mh] OR radiochemotherapy[tiab])",
"surg":f"{C} AND {R} AND (hysterectomy[tiab] OR lymphadenectomy[tiab] OR sentinel[tiab] OR trachelectomy[tiab] OR neoadjuvant[tiab] OR fertility[tiab] OR conization[tiab] OR conisation[tiab])",
"met":f"{C} AND {R} AND (metastatic[tiab] OR recurrent[tiab] OR persistent[tiab]) AND (chemotherapy[tiab] OR bevacizumab[tiab] OR pembrolizumab[tiab] OR cisplatin[tiab] OR immunotherapy[tiab] OR tisotumab[tiab] OR survival[tiab])",
"cin":f"(cervical intraepithelial neoplasia[mh] OR cervical intraepithelial neoplasia[tiab] OR adenocarcinoma in situ[tiab]) AND {R} AND (treatment[tiab] OR excision[tiab] OR LEEP[tiab] OR LLETZ[tiab] OR conization[tiab] OR imiquimod[tiab] OR therapeutic vaccine[tiab] OR vaccination[tiab] OR recurrence[tiab])",
"proton":f"{C} AND (proton therapy[mh] OR proton therapy[tiab] OR proton beam[tiab] OR carbon ion[tiab] OR carbon-ion[tiab] OR IMPT[tiab])",
"pa":f"{C} AND (para-aortic[tiab] OR paraaortic[tiab] OR oligometasta*[tiab] OR oligorecurren*[tiab]) AND (recurren*[ti] OR oligometa*[ti] OR oligorecurren*[ti] OR stereotactic[ti] OR SBRT[ti] OR metasta*[ti]) AND (radiotherapy[tiab] OR stereotactic[tiab] OR SBRT[tiab] OR chemoradi*[tiab])",
}
json.dump({"out":"lists","search":s},open("reading/request.json","w"),indent=1)
s2={k+"_old":s[k]+" AND 1970:2015[dp]" for k in ("rt","surg","cin")}
s2.update({k+"_new":s[k]+" AND 2016:2026[dp]" for k in ("rt","surg","cin")})
s2["stage"]='("FIGO 2018"[tiab] OR "2018 FIGO"[tiab] OR "2018 International Federation"[tiab]) AND (cervical cancer[ti] OR cervix[ti] OR cervical carcinoma[ti]) AND (staging[ti] OR stage[ti] OR validation[ti] OR IIIC*[ti] OR prognos*[ti]) AND (survival[tiab])'
s2["guide"]='(cervical cancer[ti] OR cervix[ti] OR cervical carcinoma[ti]) AND (guideline[pt] OR practice guideline[pt] OR guideline*[ti] OR consensus[ti] OR recommendations[ti]) AND 2018:2026[dp] AND (treatment[tiab] OR management[tiab] OR radiotherapy[tiab] OR contouring[tiab] OR delineation[tiab] OR brachytherapy[tiab] OR staging[tiab])'
json.dump({"out":"lists2","search":s2},open("reading/request.json","w"),indent=1)
