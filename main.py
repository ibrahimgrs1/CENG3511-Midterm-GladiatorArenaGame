import random
from game import (
    PLAYER_START_POSITION_X, AI_START_POSITION_X, STAMINA_FULL, ATTACK_ZONES,
    STAMINA_COST_ATTACK, STAMINA_COST_MOVE, STAMINA_GAIN_REST,
    STAMINA_GAIN_RETREAT_REST, ATTACK_RANGE_METERS,
    Fighter, calculate_distance, print_combat_state,
    move_towards_target, move_away_from_target, is_in_attack_range,
    perform_attack, calculate_effective_damage
)
from ai import ai_policy

def _to_human(msg):
    if msg is None:
        return "Your opponent waits."
    s = msg
    s = s.replace("AI ", "Your opponent ")
    s = s.replace("AI:", "Your opponent:")
    s = s.replace("AI", "Opponent")
    s = s.replace("retreated", "stepped back")
    s = s.replace("advanced", "moved in")
    s = s.replace("regained stamina", "caught a breath")
    return s


def player_turn(player, rival, rng):
    while True:
        d = calculate_distance(player, rival)
        if d <= ATTACK_RANGE_METERS:
            hint = "You are in range."
        else:
            hint = "Too far to strike."
        print("\nYour move (" + hint + ")")
        print("1) Attack        (ST -" , STAMINA_COST_ATTACK , ")  [~3 m]")
        print("2) Step forward  (ST -" , STAMINA_COST_MOVE  , ")")
        print("3) Step back     (ST -" , STAMINA_COST_MOVE  , ")")
        print("4) Catch breath  (ST +" , STAMINA_GAIN_REST  , ")")
        print("5) Retreat + breath (+" , STAMINA_GAIN_RETREAT_REST , " ST, also step back)", sep="")

        try:
            choice = int(input("Choose (1-5): ").strip())
        except ValueError:
            print("Enter a number between 1 and 5.")
            continue

        if choice == 1:
            if not is_in_attack_range(player, rival):
                print("Too far to hit. Move in first.")
                continue
            if player.stamina < STAMINA_COST_ATTACK:
                print("Not enough stamina. Rest first.")
                continue

            print("Pick a target:")
            for i, (nm, acc, dmg) in enumerate(ATTACK_ZONES, start=1):
                real_dmg = calculate_effective_damage(player, nm, dmg)
                print(i, ")", nm, "- Acc %" , int(acc * 100) , "- Dmg:", real_dmg, "(HP<50)")
            try:
                z = int(input("Area (1-3): ").strip()) - 1
                if z not in (0, 1, 2):
                    print("Enter a number between 1 and 3.")
                    continue
            except ValueError:
                print("Enter a valid number.")
                continue

            player.stamina = max(0, player.stamina - STAMINA_COST_ATTACK)
            hit, dealt, zname = perform_attack(player, rival, z, rng)
            if hit:
                print(zname, "landed. You dealt", dealt, "damage. Opponent HP:", rival.hp)
            else:
                print(zname, "missed.")
            break

        elif choice == 2:
            if player.stamina < STAMINA_COST_MOVE:
                print("Not enough stamina. Rest first.")
                continue
            before = player.x
            move_towards_target(player, rival)
            player.stamina = max(0, player.stamina - STAMINA_COST_MOVE)
            print("You moved in:", round(before, 1), "->", round(player.x, 1),
                  "(dist:", round(calculate_distance(player, rival), 1), "m )")
            break

        elif choice == 3:
            if player.stamina < STAMINA_COST_MOVE:
                print("Not enough stamina. Rest first.")
                continue
            before = player.x
            move_away_from_target(player, rival)
            player.stamina = max(0, player.stamina - STAMINA_COST_MOVE)
            print("You stepped back:", round(before, 1), "->", round(player.x, 1),
                  "(dist:", round(calculate_distance(player, rival), 1), "m )")
            break

        elif choice == 4:
            before = player.stamina
            player.stamina = min(STAMINA_FULL, player.stamina + STAMINA_GAIN_REST)
            print("You caught a breath. ST:", before, "->", player.stamina)
            break

        elif choice == 5:
            before_x = player.x
            move_away_from_target(player, rival)
            before_st = player.stamina
            player.stamina = min(STAMINA_FULL, player.stamina + STAMINA_GAIN_RETREAT_REST)
            print("You stepped back and breathed.",
                  "Pos:", round(before_x, 1), "->", round(player.x, 1),
                  "| ST:", before_st, "->", player.stamina)
            break

        else:
            print("Pick between 1 and 5.")
            continue


def main():
    rng = random.Random()
    player = Fighter(name="Gladiator", hp=100, x=PLAYER_START_POSITION_X, stamina=STAMINA_FULL)
    rival  = Fighter(name="Challenger", hp=100, x=AI_START_POSITION_X, stamina=STAMINA_FULL)

    print("The gates creak open...")
    print(player.name, "steps forward. A challenger awaits.\n")

    turn = "player"
    while player.is_alive() and rival.is_alive():
        from game import print_combat_state
        label = "You" if turn == "player" else "Opponent"
        print_combat_state(player, rival, label)

        if turn == "player":
            player_turn(player, rival, rng)
            turn = "ai"
        else:
            raw = ai_policy(rival, player, rng)
            print(_to_human(raw))
            turn = "player"

    # end
    print_combat_state(player, rival, "END")
    if player.is_alive() and not rival.is_alive():
        print("\nVictory. The crowd roars.")
    elif rival.is_alive() and not player.is_alive():
        print("\nDefeat. The dust settles around you.")
    else:
        print("\nBoth fall. Silence in the arena.")


if __name__ == "__main__":
    main()
