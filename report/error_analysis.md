# Error Analysis

- Total examples: 1600
- Total misclassifications: 194 (12.12%)

## Confusion Matrix (overall)

| | predicted: positive | predicted: negative |
|---:|---:|---:|
| gold: positive | 777 | 95 |
| gold: negative | 97 | 629 |

### google/flan-t5-base — constraint_json

| | pred:+ | pred:- |
|---:|---:|---:|
| gold:+ | 100 | 9 |
| gold:- | 8 | 81 |

Top misclassifications:

- gold=positive predicted=negative — it moves quickly , adroitly , and without fuss ; it does n't give you time to reflect on the inanity -- and the cold war datedness -- of its premise . 
  - raw: negative
- gold=negative predicted=positive — verbinski implements every hack-artist trick to give us the ooky-spookies . 
  - raw: positive
- gold=positive predicted=negative — it 's hard to imagine alan arkin being better than he is in this performance . 
  - raw: negative
- gold=negative predicted=positive — it has all the excitement of eating oatmeal . 
  - raw: positive
- gold=negative predicted=positive — it 's difficult to imagine the process that produced such a script , but here 's guessing that spray cheese and underarm noises played a crucial role . 
  - raw: positive


### google/flan-t5-base — cot_then_label

| | pred:+ | pred:- |
|---:|---:|---:|
| gold:+ | 92 | 17 |
| gold:- | 5 | 86 |

Top misclassifications:

- gold=positive predicted=negative — it moves quickly , adroitly , and without fuss ; it does n't give you time to reflect on the inanity -- and the cold war datedness -- of its premise . 
  - raw: negative
- gold=positive predicted=negative — a painfully funny ode to bad behavior . 
  - raw: negative
- gold=positive predicted=negative — it 's hard to imagine alan arkin being better than he is in this performance . 
  - raw: negative
- gold=negative predicted=positive — it has all the excitement of eating oatmeal . 
  - raw: positive
- gold=negative predicted=positive — oh come on . 
  - raw: positive


### google/flan-t5-base — few_shot_3_examples

| | pred:+ | pred:- |
|---:|---:|---:|
| gold:+ | 102 | 7 |
| gold:- | 6 | 85 |

Top misclassifications:

- gold=positive predicted=negative — it moves quickly , adroitly , and without fuss ; it does n't give you time to reflect on the inanity -- and the cold war datedness -- of its premise . 
  - raw: negative
- gold=negative predicted=positive — it has all the excitement of eating oatmeal . 
  - raw: positive
- gold=negative predicted=positive — oh come on . 
  - raw: positive
- gold=positive predicted=negative — so much facile technique , such cute ideas , so little movie . 
  - raw: negative
- gold=negative predicted=positive — / but daphne , you 're too buff / fred thinks he 's tough / and velma - wow , you 've lost weight ! 
  - raw: positive


### google/flan-t5-base — zero_shot_direct

| | pred:+ | pred:- |
|---:|---:|---:|
| gold:+ | 97 | 12 |
| gold:- | 7 | 84 |

Top misclassifications:

- gold=positive predicted=negative — it moves quickly , adroitly , and without fuss ; it does n't give you time to reflect on the inanity -- and the cold war datedness -- of its premise . 
  - raw: negative
- gold=positive predicted=negative — it 's hard to imagine alan arkin being better than he is in this performance . 
  - raw: negative
- gold=negative predicted=positive — it has all the excitement of eating oatmeal . 
  - raw: positive
- gold=negative predicted=positive — oh come on . 
  - raw: positive
- gold=positive predicted=negative — harris commands the screen , using his frailty to suggest the ravages of a life of corruption and ruthlessness . 
  - raw: negative


### google/flan-t5-small — constraint_json

| | pred:+ | pred:- |
|---:|---:|---:|
| gold:+ | 104 | 5 |
| gold:- | 25 | 66 |

Top misclassifications:

- gold=negative predicted=positive — a great ensemble cast ca n't lift this heartfelt enterprise out of the familiar . 
  - raw: positive
- gold=positive predicted=negative — it moves quickly , adroitly , and without fuss ; it does n't give you time to reflect on the inanity -- and the cold war datedness -- of its premise . 
  - raw: negative
- gold=negative predicted=positive — looks and feels like a project better suited for the small screen . 
  - raw: positive
- gold=negative predicted=positive — verbinski implements every hack-artist trick to give us the ooky-spookies . 
  - raw: positive
- gold=negative predicted=positive — for all its impressive craftsmanship , and despite an overbearing series of third-act crescendos , lily chou-chou never really builds up a head of emotional steam . 
  - raw: positive


### google/flan-t5-small — cot_then_label

| | pred:+ | pred:- |
|---:|---:|---:|
| gold:+ | 88 | 21 |
| gold:- | 13 | 78 |

Top misclassifications:

- gold=negative predicted=positive — a great ensemble cast ca n't lift this heartfelt enterprise out of the familiar . 
  - raw: positive
- gold=positive predicted=negative — it moves quickly , adroitly , and without fuss ; it does n't give you time to reflect on the inanity -- and the cold war datedness -- of its premise . 
  - raw: negative
- gold=negative predicted=positive — for all its impressive craftsmanship , and despite an overbearing series of third-act crescendos , lily chou-chou never really builds up a head of emotional steam . 
  - raw: positive
- gold=positive predicted=negative — if you 're hard up for raunchy college humor , this is your ticket right here . 
  - raw: negative
- gold=negative predicted=positive — an unwise amalgam of broadcast news and vibes . 
  - raw: positive


### google/flan-t5-small — few_shot_3_examples

| | pred:+ | pred:- |
|---:|---:|---:|
| gold:+ | 100 | 9 |
| gold:- | 17 | 74 |

Top misclassifications:

- gold=negative predicted=positive — a great ensemble cast ca n't lift this heartfelt enterprise out of the familiar . 
  - raw: positive
- gold=positive predicted=negative — it moves quickly , adroitly , and without fuss ; it does n't give you time to reflect on the inanity -- and the cold war datedness -- of its premise . 
  - raw: negative
- gold=negative predicted=positive — looks and feels like a project better suited for the small screen . 
  - raw: positive
- gold=negative predicted=positive — verbinski implements every hack-artist trick to give us the ooky-spookies . 
  - raw: positive
- gold=negative predicted=positive — an unwise amalgam of broadcast news and vibes . 
  - raw: positive


### google/flan-t5-small — zero_shot_direct

| | pred:+ | pred:- |
|---:|---:|---:|
| gold:+ | 94 | 15 |
| gold:- | 16 | 75 |

Top misclassifications:

- gold=negative predicted=positive — a great ensemble cast ca n't lift this heartfelt enterprise out of the familiar . 
  - raw: positive
- gold=positive predicted=negative — it moves quickly , adroitly , and without fuss ; it does n't give you time to reflect on the inanity -- and the cold war datedness -- of its premise . 
  - raw: negative
- gold=negative predicted=positive — looks and feels like a project better suited for the small screen . 
  - raw: positive
- gold=negative predicted=positive — verbinski implements every hack-artist trick to give us the ooky-spookies . 
  - raw: positive
- gold=negative predicted=positive — an unwise amalgam of broadcast news and vibes . 
  - raw: positive

