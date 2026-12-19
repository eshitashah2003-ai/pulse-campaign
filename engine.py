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

def plan(data):
    result = generate(data)
    b = result['brief']
    budget = b['budget']
    business = any(x in b['audience'].lower() for x in ('b2b','founder','manager','executive','enterprise','business owner'))
    social = 'LinkedIn' if business else 'Instagram'
    search = 'Google Search'
    video = 'YouTube'
    order = {'Awareness':[video,social,search], 'Sales':[search,social,video],
             'Leads':[social,search,video]}[b['goal']]
    weights = [100] if budget < 5000 else [65,35] if budget < 20000 else [50,30,20]
    remaining = budget
    channels = []
    for i, pct in enumerate(weights):
        amount = budget*pct//100 if i+1<len(weights) else remaining
        remaining -= amount
        channels.append([order[i],pct,amount])
    result['channels'] = channels
    result['reason'] = ('Business audience keywords favour LinkedIn.' if business else
                        'Instagram is the default social channel.') + ' ' + {
        'Awareness':'Video leads for reach.', 'Sales':'Search leads to capture purchase intent.',
        'Leads':'Social leads with a short enquiry form.'}[b['goal']] + ' ' + (
        'Below ₹5,000, concentrate spend on one channel.' if len(weights)==1 else
        'Below ₹20,000, split spend across two channels.' if len(weights)==2 else
        'At ₹20,000 or more, include all three channels.')
    first = channels[0][2]
    result['split'] = [first//2, first-first//2]
    return result
