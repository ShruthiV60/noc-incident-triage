from collections import defaultdict

def validate(plan):
    groups=defaultdict(list)
    for event in plan['events']:
        if event['severity'] not in ('critical','major','minor','warning','info') or type(event['service_impact']) is not bool:
            raise ValueError('Invalid severity or service_impact')
        if not all(isinstance(event[k], str) and event[k].strip() for k in ('device','alarm')):
            raise ValueError('Device and alarm must be nonempty strings')
        groups[(event['device'],event['alarm'])].append(event)
    results=[]
    for (device,alarm),events in sorted(groups.items()):
        priority='P1' if any(e['severity']=='critical' and e['service_impact'] for e in events) else 'P2' if any(e['severity'] in ('critical','major') for e in events) else 'P3'
        results.append({'device':device,'alarm':alarm,'count':len(events),'priority':priority,'next_step':'Check service reachability and escalate' if priority=='P1' else 'Review telemetry and ticket history'})
    return results

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser=argparse.ArgumentParser(description='Offline lab tool')
    parser.add_argument('input', type=Path)
    args=parser.parse_args()
    try:
        result = validate(json.loads(args.input.read_text(encoding='utf-8')))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.exit(2, f'Input error: {exc}\n')
    print(json.dumps(result, indent=2))
