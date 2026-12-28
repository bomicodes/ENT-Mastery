"""Oropharynx: one page for both staging systems (merged in v105)."""
SITE = {'slug': 'oropharynx',
 'name': 'Oropharynx',
 'group': 'Mucosal sites',
 'order': 20,
 'aliases': ['oropharynx-hpv', 'oropharynx-p16-negative'],
 'topics': ['HPV-Associated Oropharyngeal SCC', 'Tonsil SCC', 'Base of Tongue SCC', 'Transoral Robotic Surgery (TORS) for Oropharyngeal Cancer'],
 'ajcc': 'AJCC Version 9 (HPV) + AJCC 8 (p16-negative)',
 'applies_to': 'SCC of the palatine tonsil, tonsillar pillars, base of tongue, vallecula, glossotonsillar sulcus, soft palate/uvula, and lateral and posterior '
               'pharyngeal walls. HPV status decides which table you use.',
 'big_picture': 'Test HPV status first, then pick the table. T uses the same 2 and 4 cm steps in both systems. HPV-associated disease has no Tis and no '
                'T4a/T4b split, and its Stage IV means M1 only. p16-negative disease follows the usual non-viral rules, where T4 or N2 is already Stage IV.',
 'choose': [['p16+ or HPV+',
             'HPV-associated table, AJCC Version 9 (diagnoses from January 1, 2026). This includes T0: an HPV-associated neck node with no primary found.'],
            ['p16-negative', 'p16-negative table, AJCC 8.'],
            ['Untested, or p16 and HPV tests disagree', 'p16-negative table, AJCC 8.'],
            ['How to test',
             'p16 IHC is the usual test (positive = ≥70% moderate-to-strong nuclear and cytoplasmic staining). HPV-specific testing (E6/E7 mRNA ISH, or HPV '
             'DNA/RNA PCR) is recommended in addition. It is needed when p16 alone is unreliable: soft palate/uvula and other non-Waldeyer subsites, neck '
             'nodes with an unknown primary, or atypical morphology.'],
            ['p16-negative node, no primary', 'There is no T0 here. A p16-negative, EBV-negative node is staged in the cervical nodes chapter.']],
 'whats_new': ['ENE is now a nodal modifier. Unequivocal imaging-detected or clinical ENE raises cN1 and cN2 one category. Definitive microscopic ENE raises '
               'pN1 and pN2 one category. In AJCC 8, ENE did not affect N for p16+ OPC.',
               'Pathologic N1 (1-4 nodes) is split into pN1a (1 node) and pN1b (2-4 nodes), and a new pN3 exists (>4 nodes with pENE).',
               'pN0 needs at least 6 nodes examined. A negative specimen with fewer than 6 nodes is pNX for staging, and the neck is treated as cN0 for care.',
               'Pathologic stage groups were revised. pT3 now stays Stage II unless pN3, and any T4 is Stage III. Clinical stage groups keep the AJCC 8 T/N '
               'combinations, but the N categories now include ENE.',
               'T categories are unchanged in substance (CAP: no change to pT for Version 9). The Version 9 wording spells out the T4 structures: larynx, '
               'deep/extrinsic tongue muscle, medial or lateral pterygoid, pterygoid plates, hard palate, mandible, nasopharynx, skull base, or carotid '
               'encasement.',
               'p16-negative oropharynx stays on AJCC 8 for 2026.',
               'Do NOT use the AJCC 8 p16+ pathologic stage groups (T3-4 N0-1 = II; T3-4 N2 = III). They are no longer current for 2026 diagnoses.'],
 't_compare': [['TX', 'Primary tumor cannot be assessed', None],
               ['T0', 'No primary identified, but HPV-associated (p16+ or HPV-positive) cervical node metastasis present', 'Not used'],
               ['Tis', 'Not used. Tonsillar crypt and lingual tonsil epithelium lacks a continuous basement membrane.', 'Carcinoma in situ'],
               ['T1', '≤2 cm in greatest dimension', None],
               ['T2', '>2 cm but ≤4 cm', None],
               ['T3', '>4 cm, OR extension to the lingual surface of the epiglottis', None],
               ['T4 / T4a',
                'Invades any of: larynx, deep/extrinsic tongue muscle (genioglossus, hyoglossus, palatoglossus, styloglossus), medial or lateral pterygoid '
                'muscle, pterygoid plates, hard palate, mandible, nasopharynx, skull base, OR encases the carotid artery. One T4, no split.',
                'T4a, moderately advanced: invades the larynx, extrinsic (deep) muscle of the tongue, medial pterygoid, hard palate, or mandible'],
               ['T4b',
                'Not used (all T4)',
                'Very advanced: invades the lateral pterygoid muscle, pterygoid plates, lateral nasopharynx or skull base, OR encases the carotid artery'],
               ['Note',
                'Mucosal extension to the lingual surface of the epiglottis from base-of-tongue or vallecula primaries is T3, not laryngeal invasion.',
                None]],
 't': [],
 'n_clinical': [],
 'stage_groups': [],
 'm': [['M0', 'No distant metastasis'], ['M1', 'Distant metastasis (pM1 = microscopically confirmed)']],
 'systems': [{'key': 'hpv',
              'label': 'HPV-associated',
              'ajcc': 'AJCC Version 9 (2026)',
              'summary': 'Clinical N is side, then the 6 cm cutoff. Pathologic N counts positive nodes. ENE adds one step in both.',
              'n_clinical': [['NX', 'Regional nodes cannot be assessed'],
                             ['N0', 'No regional lymph node metastasis'],
                             ['cN1', 'Ipsilateral node(s), all ≤6 cm, without unequivocal ENE'],
                             ['cN2',
                              'Contralateral or bilateral node(s), all ≤6 cm, without unequivocal ENE; OR ipsilateral node(s) ≤6 cm WITH unequivocal '
                              'clinical/imaging ENE (cN1 raised one level)'],
                             ['cN3', 'Any node >6 cm; OR contralateral/bilateral nodes ≤6 cm WITH unequivocal clinical/imaging ENE (cN2 raised one level)'],
                             ['ENE (clinical)',
                              'Unequivocal imaging ENE (iENE): unequivocal tumor extension through the nodal capsule (most clearly into adjacent muscle, '
                              'salivary gland, skin/subcutaneous tissue or neurovascular bundle), or a coalescent nodal mass of ≥2 nodes. Clinical ENE: skin '
                              'invasion, muscle infiltration or dense tethering, or cranial nerve, brachial plexus, sympathetic trunk or phrenic nerve '
                              'invasion with dysfunction. Equivocal findings (capsular irregularity, fat stranding, necrosis, size alone) are scored '
                              'ENE-negative.'],
                             ['Note', 'Midline nodes count as ipsilateral. Retropharyngeal nodes are regional nodes.']],
              'n_pathologic': [['pNX',
                                'Regional nodes cannot be assessed. Per ACS/AJCC 2026 guidance, a node-negative specimen with fewer than 6 nodes is assigned '
                                'pNX (and treated as cN0 for patient care)'],
                               ['pN0', 'No regional node metastasis, with ≥6 nodes examined'],
                               ['pN1', 'Metastasis in 1-4 nodes without definitive pathologic ENE'],
                               ['pN1a', '1 node, pENE(−)'],
                               ['pN1b', '2-4 nodes, pENE(−)'],
                               ['pN2', '1-4 nodes WITH pENE; OR >4 nodes without pENE'],
                               ['pN3', '>4 nodes WITH pENE'],
                               ['Note',
                                'Only definitive pENE counts: tumor that transgresses the full thickness of the nodal capsule. Matted nodes (tumor crossing '
                                'from one node into another) and soft-tissue deposits count as ENE-positive. Adherent or conglomerate nodes without capsular '
                                'transgression do not.']],
              'stage_groups': [['Stage I', 'T0 N1 M0; T1-2 N0-1 M0'],
                               ['Stage II', 'T0-2 N2 M0; T3 N0-2 M0'],
                               ['Stage III', 'Any T N3 M0; T4 any N M0'],
                               ['Stage IV', 'Any T any N M1']],
              'stage_groups_pathologic': [['Stage I', 'T0 N1 M0 (N1a/N1b); T1-2 N0-1 M0 (N0, N1a, N1b)'],
                                          ['Stage II', 'T0-2 N2-3 M0; T3 N0-2 M0'],
                                          ['Stage III', 'T3 N3 M0; T4 any N M0'],
                                          ['Stage IV', 'Any T any N M1']]},
             {'key': 'neg',
              'label': 'p16-negative',
              'ajcc': 'AJCC 8th edition',
              'summary': 'N is size, number and side. Clinically overt ENE goes straight to cN3b. Stage groups match oral cavity, larynx and hypopharynx.',
              'n_clinical': [['NX', 'Regional nodes cannot be assessed'],
                             ['N0', 'No regional lymph node metastasis'],
                             ['N1', 'Single ipsilateral node ≤3 cm, ENE(−)'],
                             ['N2a', 'Single ipsilateral node >3 cm but ≤6 cm, ENE(−)'],
                             ['N2b', 'Multiple ipsilateral nodes, none >6 cm, ENE(−)'],
                             ['N2c', 'Bilateral or contralateral nodes, none >6 cm, ENE(−)'],
                             ['N3a', 'Any node >6 cm, ENE(−)'],
                             ['N3b',
                              'Any node(s) with clinically overt ENE(+): skin invasion, deep fixation to muscle or adjacent structures, or nerve invasion with '
                              'dysfunction. Imaging alone is not enough.'],
                             ['Note', 'Midline nodes count as ipsilateral.']],
              'n_pathologic': [['pNX', 'Regional nodes cannot be assessed'],
                               ['pN0', 'No regional lymph node metastasis'],
                               ['pN1', 'Single ipsilateral node ≤3 cm, ENE(−)'],
                               ['pN2a', 'Single ipsilateral node ≤3 cm, ENE(+); OR single ipsilateral node >3 cm but ≤6 cm, ENE(−)'],
                               ['pN2b', 'Multiple ipsilateral nodes, none >6 cm, ENE(−)'],
                               ['pN2c', 'Bilateral or contralateral nodes, none >6 cm, ENE(−)'],
                               ['pN3a', 'Node >6 cm, ENE(−)'],
                               ['pN3b',
                                'Single ipsilateral node >3 cm, ENE(+); OR multiple ipsilateral, contralateral or bilateral nodes with any ENE(+); OR a single '
                                'contralateral node of any size, ENE(+)']],
              'stage_groups': [['Stage 0', 'Tis N0 M0'],
                               ['Stage I', 'T1 N0 M0'],
                               ['Stage II', 'T2 N0 M0'],
                               ['Stage III', 'T3 N0 M0; T1-3 N1 M0'],
                               ['Stage IVA', 'T4a N0-1 M0; T1-4a N2 M0'],
                               ['Stage IVB', 'Any T N3 M0; T4b any N M0'],
                               ['Stage IVC', 'Any T any N M1']],
              'stage_groups_pathologic': []}],
 'memory_hooks': ['T size ladder for both: 2 and 4 cm. The lingual surface of the epiglottis is the T3 shortcut.',
                  "HPV: Clinical N reads 'side, then size': cN1 one side, cN2 both or the other side, cN3 >6 cm. Clinical ENE adds one step.",
                  "HPV: Path N counts '1, 2-4, more than 4': pN1a, pN1b, pN2. Pathologic ENE adds one step. pN3 = >4 nodes AND ENE.",
                  "HPV: 'Six to say zero': you need ≥6 negative nodes to call pN0. Otherwise it is pNX.",
                  'HPV: Clinical stage ladder: I = T≤2 and N≤1. II = T3 or N2. III = T4 or N3. IV = M1 only.',
                  'HPV: Path ladder: small T (T0-2) stays Stage II even at pN3. pT3 reaches Stage III only with pN3. Any pT4 is Stage III.',
                  'ENE: HPV-associated goes up one step. p16-negative jumps to N3b when it is clinically overt.',
                  'p16-negative: Pterygoids: Medial = Moderate (T4a). Lateral = Lethal (T4b).',
                  "p16-negative: T4a list 'LET HP-M': Larynx, Extrinsic Tongue muscle, Hard Palate, Medial pterygoid, Mandible.",
                  'p16-negative: T4b: lateral pterygoid, pterygoid plates, lateral nasopharynx, skull base, carotid encasement.',
                  'p16-negative N: 3 and 6 cm, then a-b-c (single, multiple ipsilateral, contralateral or bilateral).'],
 'algorithm': [{'stage': 'Early',
                'treatment': 'Single-modality therapy where possible, in both groups. Either transoral surgery (TORS/TLM) with neck dissection, or definitive '
                             'RT (about 70 Gy) including the elective neck. Choose by expected function and the likelihood of needing adjuvant therapy.',
                'by_system': [['HPV-associated',
                               'cT1-2 N0-1 without ENE (Stage I). Neck dissection is ipsilateral levels II-IV, and bilateral for base of tongue or tumors near '
                               'midline. Concurrent cisplatin is added for cN1 disease in many centers, especially multiple nodes. Practice varies here. '
                               'ORATOR: TORS and RT gave similar swallowing QOL at 1 year, with numerically better results after RT.'],
                              ['p16-negative', 'Stage I-II, and selected T1-2 N1.']]},
               {'stage': 'After surgery',
                'treatment': 'Adjuvant RT for intermediate-risk features (pT3-4, multiple positive nodes, PNI, LVI, close margins). Add concurrent cisplatin '
                             'for a positive margin or ENE (EORTC 22931 / RTOG 9501).',
                'by_system': [['HPV-associated',
                               'Using ENE as a chemo trigger is debated, but it remains standard outside trials. ECOG 3311 tested reduced-dose adjuvant RT for '
                               'intermediate risk. Exact NCCN nodal thresholds have not been confirmed against Version 9 categories.'],
                              ['p16-negative', 'pN2-3 is a reason for adjuvant RT.']]},
               {'stage': 'Locoregionally advanced',
                'treatment': 'Concurrent high-dose cisplatin (100 mg/m² every 3 weeks; weekly 40 mg/m² is a common alternative) with RT to 70 Gy. Primary '
                             'surgery with adjuvant therapy is an option for selected resectable disease.',
                'by_system': [['HPV-associated',
                               'Clinical Stage II-III. Do not replace cisplatin with cetuximab: RTOG 1016 and De-ESCALaTE both showed worse outcomes with '
                               'cetuximab-RT in HPV+ OPC. For cisplatin-ineligible patients: RT alone, RT + cetuximab, or carboplatin-based options (NRG '
                               'HN004: durvalumab-RT was not better than cetuximab-RT). Reduced-dose RT and treatment de-escalation (e.g., NRG HN002/HN005, '
                               'PATHOS) remain trial-only. This area is contested. KEYNOTE-689 (perioperative pembrolizumab) enrolled p16-positive OPC only if '
                               'T4 N0-N2 (AJCC 8 stage III); other HPV-associated OPC was not eligible, so its role here is limited to that subset.'],
                              ['p16-negative',
                               'Stage III-IVA. Perioperative pembrolizumab (KEYNOTE-689) is an option for resectable stage III-IVA disease with CPS ≥1 when '
                               'surgery is chosen. Induction chemotherapy (TPF) has no proven survival benefit over concurrent chemoRT; NCCN lists it only as '
                               'a lower-category option for selected patients (contested). Bonner: cetuximab-RT beat RT alone, but cisplatin is preferred '
                               'whenever the patient is eligible.'],
                              ['p16-negative, very advanced',
                               'Stage IVB (T4b or N3). Concurrent cisplatin-RT for good-performance patients, or a clinical trial. Neck dissection is planned '
                               'or response-guided for bulky N3 disease.']]},
               {'stage': 'Response assessment after chemoRT',
                'treatment': 'PET-CT about 12 weeks after treatment. If there is a complete metabolic response, observe the neck. Neck dissection is reserved '
                             'for residual or progressive disease.',
                'notes': 'PET-NECK (Mehanna, NEJM 2016): PET-CT surveillance was non-inferior to planned neck dissection and avoided most dissections. HPV+ '
                         'nodes may regress slowly, so equivocal PET can be reimaged.'},
               {'stage': 'Recurrent / metastatic (M1)',
                'treatment': 'Salvage surgery or re-irradiation for locoregional recurrence. For M1: pembrolizumab ± platinum/5-FU by CPS (KEYNOTE-048). '
                             'Consider local ablative therapy for limited (oligometastatic) disease in selected patients.',
                'notes': 'Nivolumab after platinum failure (CheckMate 141). EXTREME (cetuximab + platinum + 5-FU) for patients who are not candidates for '
                         'immunotherapy.',
                'by_system': [['HPV-associated',
                               'Metastatic HPV+ disease may present late (>2 years) and at unusual sites. Local therapy for oligometastases is reasonable but '
                               'not proven to improve survival (contested).']]}],
 'pitfalls': ['Unknown, untested or discordant p16/HPV status: use the p16-negative table.',
              'In Version 9, ENE moves HPV-associated N up ONE category (cN1→cN2, pN1→pN2). This differs from the AJCC 8 non-viral rule, where clinical ENE '
              'jumps straight to N3b.',
              'A pT2 tumor with >4 nodes and ENE (pN3) is pathologic Stage II, not III. Only pT3 N3 or any pT4 reaches pathologic Stage III.',
              'Fewer than 6 negative nodes = pNX, not pN0.',
              'Only unequivocal ENE counts clinically. Capsular irregularity, fat stranding, necrosis, recent biopsy changes or size alone do not count.',
              'p16-negative: medial pterygoid invasion is T4a, but lateral pterygoid invasion is T4b.',
              "Mucosal spread from the base of tongue onto the lingual epiglottis is T3, not 'laryngeal invasion' T4a.",
              'p16-negative: a single small node with clinical skin fixation is cN3b and Stage IVB, even with a T1 primary.',
              'Cetuximab-RT is inferior to cisplatin-RT in HPV+ disease (RTOG 1016, De-ESCALaTE), so it is not a de-escalation option.'],
 'drills': [{'case': 'A 52-year-old nonsmoker has a 2.5 cm p16+ left tonsil SCC and a single 3 cm left level II node. CT shows smooth nodal margins with no '
                     'ENE. PET shows no distant disease.',
             'question': 'What is the clinical stage (Version 9)?',
             'choices': ['Stage I', 'Stage II', 'Stage III', 'Stage IVA'],
             'answer': 0,
             'explanation': 'T2 (>2 cm but ≤4 cm). Ipsilateral node ≤6 cm without ENE = cN1. T2 N1 M0 = Stage I. Stage IVA does not exist in the '
                            'HPV-associated system.'},
            {'case': 'A 64-year-old heavy smoker has a 3.5 cm p16-negative right tonsil SCC with two ipsilateral level II-III nodes (largest 3.8 cm). There is '
                     'no clinical ENE and no distant disease.',
             'question': 'What is the clinical stage?',
             'choices': ['Stage III', 'Stage IVA', 'Stage IVB', 'Stage II'],
             'answer': 1,
             'explanation': 'T2 (>2 cm but ≤4 cm). Multiple ipsilateral nodes ≤6 cm, ENE(−) = N2b. T2 N2b M0 = Stage IVA (T1-4a N2).'},
            {'case': 'A 1.8 cm HPV-associated base-of-tongue SCC has a single 4 cm ipsilateral node. CT shows unequivocal infiltration of the node into the '
                     'sternocleidomastoid muscle.',
             'question': 'What is the clinical stage?',
             'choices': ['Stage I', 'Stage III', 'Stage II', 'Stage IV'],
             'answer': 2,
             'explanation': 'T1. The node would be cN1 (ipsilateral ≤6 cm), but unequivocal imaging ENE raises it one level to cN2. T1 N2 M0 = Stage II (T0-2 '
                            'N2).'},
            {'case': 'A 2 cm p16-negative base-of-tongue SCC spreads along the mucosa onto the lingual surface of the epiglottis. There is no invasion of the '
                     'pre-epiglottic space or larynx.',
             'question': 'What is the T category?',
             'choices': ['T2', 'T4a', 'T3', 'T1'],
             'answer': 2,
             'explanation': 'Extension to the lingual surface of the epiglottis = T3, regardless of size. It is not laryngeal invasion, so it is not T4a.'},
            {'case': 'A 3 cm HPV-associated tonsil SCC has bilateral level II nodes (largest 3.5 cm). One shows unequivocal invasion of the adjacent internal '
                     'jugular vein wall and surrounding muscle on CT.',
             'question': 'What is the clinical stage?',
             'choices': ['Stage II', 'Stage III', 'Stage IV', 'Stage I'],
             'answer': 1,
             'explanation': 'T2. Bilateral nodes ≤6 cm = cN2, and unequivocal ENE raises it to cN3. Any T N3 M0 = Stage III. Stage IV is reserved for M1.'},
            {'case': 'A p16-negative tonsil SCC invades the lateral pterygoid muscle on MRI. There is a single 2 cm ipsilateral node without ENE.',
             'question': 'What are the T category and stage?',
             'choices': ['T4a, Stage IVA', 'T3, Stage III', 'T4b, Stage IVB', 'T4a, Stage IVB'],
             'answer': 2,
             'explanation': 'Lateral pterygoid invasion = T4b (medial pterygoid would be T4a). T4b any N M0 = Stage IVB.'},
            {'case': 'After TORS and ipsilateral neck dissection for a 1.7 cm p16+ tonsil SCC, 3 of 24 nodes are positive (largest 2.8 cm). There is no '
                     'extranodal extension.',
             'question': 'What are the pN category and pathologic stage?',
             'choices': ['pN1a, Stage I', 'pN1b, Stage I', 'pN2, Stage II', 'pN1b, Stage II'],
             'answer': 1,
             'explanation': '2-4 positive nodes without pENE = pN1b. pT1 pN1b M0 = pathologic Stage I (T1-2 N0-1).'},
            {'case': 'A 1.8 cm p16-negative soft palate SCC has a 2.5 cm ipsilateral level II node that is fixed to the overlying skin, with skin involvement '
                     'on exam.',
             'question': 'What is the clinical stage?',
             'choices': ['Stage III', 'Stage IVA', 'Stage IVC', 'Stage IVB'],
             'answer': 3,
             'explanation': 'T1. Clinically overt ENE (skin involvement) = cN3b whatever the node size. Any N3 = Stage IVB.'},
            {'case': 'A pT2 HPV-associated base-of-tongue SCC is resected with bilateral neck dissections. 6 of 38 nodes are positive, and two show definitive '
                     'pathologic ENE. Margins are clear.',
             'question': 'What is the pathologic stage?',
             'choices': ['Stage II', 'Stage III', 'Stage IV', 'Stage I'],
             'answer': 0,
             'explanation': '>4 nodes = pN2, and definitive pENE raises it to pN3. Under Version 9 pathologic groups, T0-2 N2-3 = Stage II. Only pT3 N3 or any '
                            'pT4 is pathologic Stage III.'},
            {'case': 'Biopsy of a tonsil SCC was sent without p16 IHC or HPV testing, and the block is exhausted. The tumor is 3 cm with a single 2 cm '
                     'ipsilateral node.',
             'question': 'Which staging system and stage apply?',
             'choices': ['p16-negative AJCC 8: T2 N1, Stage III',
                         'HPV-associated V9: T2 N1, Stage I',
                         'Cervical nodes/unknown primary chapter',
                         'Stage cannot be assigned until HPV status is known'],
             'answer': 0,
             'explanation': 'When p16/HPV status is unknown, use the p16-negative system. T2 N1 M0 = Stage III (T1-3 N1).'},
            {'case': 'A p16+ tonsil SCC (pT1) is excised transorally with a limited level II dissection. Pathology finds 5 lymph nodes, all negative.',
             'question': 'How is the pathologic N category assigned under Version 9?',
             'choices': ['pN0', 'pN1a', 'pN1b', 'pNX'],
             'answer': 3,
             'explanation': 'Version 9 requires ≥6 nodes examined to assign pN0. Per ACS/AJCC 2026 guidance, with fewer than 6 negative nodes physicians and '
                            'registrars assign pNX, and the neck is treated as cN0 for patient care.'},
            {'case': 'After TORS and neck dissection for a pT2 p16-negative tonsil SCC, the deep margin is microscopically positive. One of 22 nodes is '
                     'positive (1.5 cm, ENE−).',
             'question': 'What is the best adjuvant treatment, if re-resection is not feasible?',
             'choices': ['Observation', 'Postoperative RT with concurrent cisplatin', 'Postoperative RT alone', 'Adjuvant cetuximab'],
             'answer': 1,
             'explanation': 'A positive margin (or ENE) is the high-risk indication for adding concurrent cisplatin to postoperative RT (EORTC 22931 / RTOG '
                            '9501). Staging: pT2 pN1 = Stage III.'},
            {'case': 'A fit 60-year-old with HPV-associated tonsil SCC, T2 N2 (contralateral node, no ENE), clinical Stage II, wants nonsurgical treatment. '
                     'Renal function and hearing are normal.',
             'question': 'What is the recommended standard treatment?',
             'choices': ['RT + cetuximab, to reduce toxicity',
                         'Concurrent cisplatin with RT to 70 Gy',
                         'Reduced-dose RT (60 Gy) alone',
                         'Induction TPF then RT alone'],
             'answer': 1,
             'explanation': 'Cisplatin-based chemoRT is standard. RTOG 1016 and De-ESCALaTE showed cetuximab-RT is inferior to cisplatin-RT in HPV+ OPC. Dose '
                            'de-escalation is trial-only.'},
            {'case': 'A neck dissection for a p16-negative base-of-tongue SCC shows a single 1.5 cm CONTRALATERAL node with microscopic ENE. The ipsilateral '
                     'nodes are negative.',
             'question': 'What is the pN category?',
             'choices': ['pN2c', 'pN2a', 'pN3b', 'pN1'],
             'answer': 2,
             'explanation': 'A single contralateral node of any size with ENE(+) = pN3b. Without ENE it would be pN2c.'},
            {'case': 'A 1.9 cm p16+ tonsil SCC is treated with TORS and neck dissection. Margins are clear, but 2 of 20 nodes show definitive extranodal '
                     'extension.',
             'question': 'What is the pN category, and what adjuvant treatment is standard outside a trial?',
             'choices': ['pN1b; observation', 'pN1b; RT alone', 'pN3; RT alone', 'pN2; postoperative RT with concurrent cisplatin'],
             'answer': 3,
             'explanation': '1-4 nodes WITH pENE = pN2 (pT1 pN2 = pathologic Stage II). ENE remains an NCCN indication for adding concurrent cisplatin to '
                            'adjuvant RT. Its added value in HPV+ disease is debated, but this is standard outside trials.'}],
 'sources': [["Evans M, Huang SH, Ho AS, O'Sullivan B, et al. HPV-Associated Oropharyngeal Squamous Cell Carcinoma: Key Updates to the AJCC/UICC TNM9 Staging "
              'System. Ann Surg Oncol 2026 (doi:10.1245/s10434-026-19496-2), record page only',
              'https://researchworks.creighton.edu/esploro/outputs/journalArticle/HPV-Associated-Oropharyngeal-Squamous-Cell-Carcinoma--/991006263490702656'],
             ['Radiology: Imaging Cancer 2026;8(5): HPV-associated OPSCC, an imaging framework for AJCC Version 9 TNM staging (T, cN with iENE, pN, clinical '
              'and pathologic stage groups)',
              'https://pubs.rsna.org/doi/10.1148/rycan.260013'],
             ['CAP Cancer Protocol: HPV-Associated Oropharynx Resection v1.0.0.0, April 2026 (AJCC 9 pT/pN, 6-node pN0 rule, pENE)',
              'https://documents.cap.org/protocols/HN.HPV-Assoc_Oropharynx.RES_1.0.0.0.REL_CAPCP.pdf'],
             ['ACS/AJCC: Staging insights into new 2026 changes (ENE modifier, testing, 6-node rule, current staging list)',
              'https://www.facs.org/media/wlmmwiz0/ajcc-staging-insights-into-new-2026-changes-and-clarification-of-staging-issues.pdf'],
             ['NHS England NDRS: TNM9 staging sheet, pharynx (HPV-associated oropharynx clinical and pathological stage groups)',
              'https://digital.nhs.uk/ndrs/data/cancer-data-training-materials/staging-sheets-v9/pharynx'],
             ["Ho AS, Huang SH, O'Sullivan B, et al. Derivation and validation of the AJCC9V pathological stage classification for HPV-positive OPC. Lancet "
              'Oncol 2025;26(8):1113-1122 (abstract)',
              'https://www.em-consulte.com/article/1753035/derivation-and-validation-of-the-ajcc9v-pathologic'],
             ['Gillison ML et al. RTOG 1016. Lancet 2019;393:40-50; Mehanna H et al. De-ESCALaTE HPV. Lancet 2019;393:51-60', ''],
             ['Mehanna H et al. PET-CT surveillance vs neck dissection (PET-NECK). NEJM 2016;374:1444-1454', ''],
             ['Burtness B et al. KEYNOTE-048. Lancet 2019', ''],
             ['NCCN Guidelines: Head and Neck Cancers (2026)', 'https://www.nccn.org/guidelines/category_1'],
             ['ACS/AJCC: Oropharynx (HPV-associated) and salivary glands, insights from expert panel (V9 cN/pN wording, p16-alone caveats, discordant or '
              'untested = HPV-independent)',
              'https://www.facs.org/media/ov3f0ch0/ajcc-oropharynx-hpv-associated-and-salivary-glands-insights-from-expert-panel.pdf'],
             ['CAP Cancer Protocol: HPV-Associated Oropharynx v1.1.0.0, June 2026 (no change to pT for Version 9; 6-node pN0 rule)',
              'https://documents.cap.org/protocols/HN.HPV-Assoc_Oropharynx.Res_1.1.0.0.REL_CAPCP.pdf'],
             ['Uppaluri R et al. Neoadjuvant and adjuvant pembrolizumab in locally advanced head and neck cancer (KEYNOTE-689). NEJM 2025 (eligibility: p16+ '
              'OPC only if T4 N0-N2)',
              'https://pubmed.ncbi.nlm.nih.gov/40532178/'],
             ['AJCC Cancer Staging Manual, 8th ed (2017), Ch 10 Pharynx: oropharynx (p16−) and hypopharynx', ''],
             ['CAP Cancer Protocol: Larynx v4.3.0.0 (AJCC 8 pN wording for non-viral sites)',
              'https://documents.cap.org/protocols/HN.Larynx_4.3.0.0.REL_CAPCP.pdf'],
             ['ACS/AJCC 8th edition head and neck staging: major changes', 'https://www.facs.org/media/i2kn34ed/head-and-neck-8th-ed.pdf'],
             ['ACS/AJCC 8th edition head and neck staging handout (ENE applies to p16− OPC, hypopharynx, larynx and sinonasal)',
              'https://www.facs.org/media/1yupvrfo/8th-edition_head-neck-staging_handout.pdf'],
             ['Bernier J et al. NEJM 2004; Cooper JS et al. NEJM 2004 (postoperative chemoRT)', ''],
             ['Bonner JA et al. NEJM 2006 (RT ± cetuximab)', ''],
             ['CAP Cancer Protocol: HPV-Independent Oropharynx and Hypopharynx v1.0.0.0 (AJCC 8 oropharynx pT4a/pT4b, lingual epiglottis note, '
              'unknown/discordant HPV status)',
              'https://documents.cap.org/protocols/HN.HPV-Ind_Oropharynx_Hypopharynx_1.0.0.0.REL_CAPCP.pdf']],
 'verify_notes': 'Merged 2026-12-27 from the former oropharynx-hpv and oropharynx-p16-negative pages; no staging definitions changed. HPV page notes: '
                 'Reviewer: every T, cN, pN, clinical and pathologic stage row was confirmed against the CAP HPV-associated oropharynx protocol (v1.0.0.0 '
                 'April 2026 and v1.1.0.0), the ACS/AJCC expert-panel slides, the RSNA Radiology: Imaging Cancer 2026 article and the NHS NDRS TNM9 sheet; all '
                 'agree. The full text of Evans et al. (Ann Surg Oncol 2026) could not be opened. Corrected: removed the unsupported claim that DNA PCR is not '
                 'used and DNA ISH is no longer recommended (CAP lists HPV DNA PCR as an accepted method); added that discordant or untested cases are staged '
                 "as HPV-independent; reworded the 'T4 newly explicit' bullet because CAP states pT is unchanged for Version 9; removed an unsourced note that "
                 'extrinsic tongue muscle T4 needs imaging proof; corrected KEYNOTE-689 (p16+ OPC was eligible only if T4 N0-N2). pNX for fewer than 6 '
                 'negative nodes is confirmed by ACS/AJCC 2026 slides. Still unconfirmed: how pN is assigned when fewer than 6 nodes are examined but some are '
                 'positive, and whether NCCN 2026 algorithms are keyed to Version 9 stage groups. p16-negative page notes: Reviewer: T1-T4b (including medial '
                 'vs lateral pterygoid and the lingual epiglottis note) and pN were confirmed verbatim against the CAP HPV-Independent Oropharynx and '
                 'Hypopharynx protocol v1.0.0.0 (AJCC 8). The rule that unknown or discordant HPV status is staged here is now confirmed by that protocol and '
                 'the ACS/AJCC expert-panel slides. Stage groups and drills re-derived and correct. Corrected: added discordant p16/HPV cases to the scope, '
                 'and reworded a garbled induction-chemotherapy note. The NCCN category for induction chemotherapy is from knowledge; I did not open NCCN '
                 '2026.'}
