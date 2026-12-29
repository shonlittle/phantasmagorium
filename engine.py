"""Select takes with bounded retries. All estimated costs are integer cents."""
import argparse
import json
from pathlib import Path


def select(shots, budget, attempt, threshold=85, limit=3):
    if type(budget) is not int or budget < 0 or limit < 1:
        raise ValueError("Invalid budget or limit")
    results = []
    spent = 0
    for shot in shots:
        price = shot["cents"]
        if type(price) is not int or price < 0:
            raise ValueError("Invalid take price")
        takes = []
        prompt = shot["prompt"]
        for index in range(limit):
            if spent + price > budget:
                break
            spent += price
            take = attempt(shot, index, prompt)
            if type(take["score"]) is not int or not 0 <= take["score"] <= 100:
                raise ValueError("Invalid score")
            takes.append(dict(take, prompt=prompt))
            if take["score"] >= threshold:
                break
            prompt = shot["prompt"] + " " + take["correction"]
        best = max(takes, key=lambda t: t["score"], default=None)
        results.append(dict(shot=shot["id"], takes=takes,
                            selected=best and best["file"],
                            review=not best or best["score"] < threshold))
    return dict(estimated_cents=spent, shots=results)


def simulate(shot, index, prompt):
    return shot["fixtures"][index]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    data = json.loads(args.project.read_text())
    print(json.dumps(select(data["shots"], data["budget"], simulate), indent=2))
