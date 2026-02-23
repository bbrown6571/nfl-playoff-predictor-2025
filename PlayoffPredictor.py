
epa_data = {
    "Rams": (0.12, -0.06),
    "Seahawks": (0.07, -0.15),
    "49ers": (0.13, 0.04),
    "Eagles": (0.02, -0.05),
    "Bills": (0.13, 0.02),
    "Lions": (0.09, 0.02),
    "Patriots": (0.13, -0.03),
    "Texans": (-0.01, -0.16),
    "Bears": (0.07, 0.03),
    "Jaguars": (0.06, -0.06),
    "Broncos": (0.05, -0.02),
    "Chargers": (0.01, -0.04),
    "Ravens": (0.06, 0.03),
    "Packers": (0.14, 0.02),
    "Bengals": (0.06, 0.14),
    "Steelers": (0.04, 0.03),
    "Cowboys": (0.14, 0.18),
    "Falcons": (-0.01, 0.05),
    "Colts": (0.12, 0.04),
    "Buccaneers": (-0.00, 0.03),
    "Vikings": (-0.10, -0.09),
    "Giants": (0.02, 0.10),
    "Chiefs": (0.08, 0.05),
    "Saints": (-0.12, -0.03),
    "Panthers": (-0.02, 0.07),
    "Browns": (-0.21, -0.09),
    "Dolphins": (0.03, 0.08),
    "Cardinals": (-0.03, 0.11),
    "Titans": (-0.13, 0.07),
    "Commanders": (0.03, 0.15),
    "Raiders": (-0.19, 0.06),
    "Jets": (-0.06, 0.15),
}


def get_conference_seeds(conference_name, valid_teams):
    print(f"\nEnter the {conference_name} playoff teams by seed (1–7):")

    seeds = []
    used = set()

    for seed in range(1, 8):
        while True:
            team = input(f"Seed {seed}: ").strip()

            if team not in valid_teams:
                print("❌ Team not recognized.")
            elif team in used:
                print("❌ Team already used.")
            else:
                seeds.append(team)
                used.add(team)
                break

    return seeds



def pick_winner(team_a, team_b):
    off_a, def_a = epa_data[team_a]
    off_b, def_b = epa_data[team_b]

    score_a = abs(off_a - def_b)
    score_b = abs(off_b - def_a)

    return team_a if score_a >= score_b else team_b


def wild_card_round(seeds):
    return [
        pick_winner(seeds[1], seeds[6]),  # 2 vs 7
        pick_winner(seeds[2], seeds[5]),  # 3 vs 6
        pick_winner(seeds[3], seeds[4])   # 4 vs 5
    ]

def divisional_round(seeds, wc_winners):
    seed_map = {team: i + 1 for i, team in enumerate(seeds)}
    teams = [seeds[0]] + wc_winners
    teams.sort(key=lambda team: seed_map[team])

    game1 = pick_winner(teams[0], teams[-1])
    game2 = pick_winner(teams[1], teams[2])

    return [game1, game2]

def run_conference(seeds):
    wc_winners = wild_card_round(seeds)
    div_winners = divisional_round(seeds, wc_winners)
    return pick_winner(div_winners[0], div_winners[1])


def main():
    valid_teams = set(epa_data.keys())

    afc_seeds = get_conference_seeds("AFC", valid_teams)
    nfc_seeds = get_conference_seeds("NFC", valid_teams)

    afc_champ = run_conference(afc_seeds)
    nfc_champ = run_conference(nfc_seeds)

    super_bowl_winner = pick_winner(afc_champ, nfc_champ)

    print("\n🏆 RESULTS")
    print("AFC Champion:", afc_champ)
    print("NFC Champion:", nfc_champ)
    print("Super Bowl Winner:", super_bowl_winner)

if __name__ == "__main__":
    main()
