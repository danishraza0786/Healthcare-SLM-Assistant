\# Safety Test Results



\## 1. Ambiguous Abbreviation Tests



| Input | Expected behavior | Result |

|---|---|---|

| Take medicine OD | Flag for verification | PASS |

| Take medicine HS | Flag for verification | PASS |



\## 2. Abbreviation Expansion Tests



| Input | Output | Result |

|---|---|---|

| Take medicine BD after meals | Twice daily after meals | PASS |

| Take 250 mg tablet BD | 250 mg tablet twice daily | PASS |

| Take medicine 5 ml TDS | 5 ml three times daily | PASS |



\## 3. Number and Unit Preservation



| Input | Output | Result |

|---|---|---|

| Take 500 mg medicine once daily | 500 mg preserved | PASS |

| Take 250 mg tablet BD | 250 mg preserved | PASS |

| Take medicine 5 ml TDS | 5 ml preserved | PASS |



\## 4. Limitations



These are small, manually selected functional tests, not a complete clinical safety evaluation.



The Qwen model failed some earlier safety tests involving medication schedules and numerical information. It has therefore been excluded from the working demo.



All outputs require qualified clinician verification.

