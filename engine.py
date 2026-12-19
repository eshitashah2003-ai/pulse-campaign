GOALS = {'Leads': ('Request details', 'cost per lead', 'lower'),
         'Sales': ('Shop now', 'cost per purchase', 'lower'),
         'Awareness': ('Learn more', 'click-through rate', 'higher')}

def generate(data):
    if not isinstance(data, dict):
        raise ValueError('Enter a campaign brief.')
    brief = {}
    for key, limit in [('product',90), ('audience',120), ('benefit',130), ('goal',12)]:
        value = data.get(key)
        if not isinstance(value,str) or not 1 <= len(value.strip()) <= limit:
            raise ValueError('Check your ' + key)
        brief[key] = value.strip()
    if brief['goal'] not in GOALS:
        raise ValueError('Choose a valid goal.')
    budget = data.get('budget')
    if type(budget) != int or not 100 <= budget <= 100000000:
        raise ValueError('Enter a whole rupee budget from 100 to 100,000,000.')
    brief['budget'] = budget
    cta, metric, direction = GOALS[brief['goal']]
    return dict(brief=brief, cta=cta, metric=metric, direction=direction,
                headlines=[brief['benefit'].rstrip('.'), 'Why choose '+brief['product'].rstrip('?')+'?'],
                body=f"{brief['product']} for {brief['audience'].rstrip('.')}.")
