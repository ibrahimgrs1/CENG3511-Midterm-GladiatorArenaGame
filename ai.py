from game import (
    ATTACK_RANGE_METERS, STAMINA_FULL, STAMINA_WARNING_LEVEL,
    STAMINA_COST_MOVE, STAMINA_COST_ATTACK, STAMINA_GAIN_REST,
    STAMINA_GAIN_RETREAT_REST,
    calculate_distance, move_towards_target, move_away_from_target, perform_attack
)

def ai_policy(ai, player, rng):
    d = calculate_distance(ai, player)

    # low stamina get rest
    if ai.stamina < STAMINA_WARNING_LEVEL:
        if d <= ATTACK_RANGE_METERS:
            prev_x = ai.x
            move_away_from_target(ai, player)
            prev_st = ai.stamina
            ai.stamina = min(STAMINA_FULL, ai.stamina + STAMINA_GAIN_RETREAT_REST)
            return "AI tired: retreated and rested. X: " + str(round(prev_x,1)) + " -> " + str(round(ai.x,1)) + " | ST: " + str(prev_st) + " -> " + str(ai.stamina)
        else:
            prev_st = ai.stamina
            ai.stamina = min(STAMINA_FULL, ai.stamina + STAMINA_GAIN_REST)
            return "AI tired: rested. ST: " + str(prev_st) + " -> " + str(ai.stamina)

    # out of range move if possible else rest
    if d > ATTACK_RANGE_METERS:
        if ai.stamina >= STAMINA_COST_MOVE:
            prev_x = ai.x
            move_towards_target(ai, player)
            ai.stamina = max(0, ai.stamina - STAMINA_COST_MOVE)
            return "AI advanced. X: " + str(round(prev_x,1)) + " -> " + str(round(ai.x,1))
        else:
            prev_st = ai.stamina
            ai.stamina = min(STAMINA_FULL, ai.stamina + STAMINA_GAIN_REST)
            return "AI rested. ST: " + str(prev_st) + " -> " + str(ai.stamina)

    # step back and rest
    if ai.stamina < player.stamina:
        prev_x = ai.x
        move_away_from_target(ai, player)
        prev_st = ai.stamina
        ai.stamina = min(STAMINA_FULL, ai.stamina + STAMINA_GAIN_RETREAT_REST)
        return "AI regained stamina. X: " + str(round(prev_x,1)) + " -> " + str(round(ai.x,1)) + " | ST: " + str(prev_st) + " -> " + str(ai.stamina)

    if ai.stamina >= STAMINA_COST_ATTACK:

        if player.hp <= 30:
            z = 2
        elif ai.hp < player.hp and (ai.stamina - STAMINA_COST_ATTACK >= 10 or player.stamina <= 12):
            z = 0
        else:
            z = 1

        ai.stamina = max(0, ai.stamina - STAMINA_COST_ATTACK)
        hit, dealt, zname = perform_attack(ai, player, z, rng)
        if hit:
            return "AI hit " + zname + ". Dmg: " + str(dealt) + ". Player HP: " + str(player.hp)
        else:
            return "AI missed " + zname + "."

    # cannot attack get back and rest
    prev_x = ai.x
    move_away_from_target(ai, player)
    prev_st = ai.stamina
    ai.stamina = min(STAMINA_FULL, ai.stamina + STAMINA_GAIN_RETREAT_REST)
    return "AI retreated and rested. X: " + str(round(prev_x,1)) + " -> " + str(round(ai.x,1)) + " | ST: " + str(prev_st) + " -> " + str(ai.stamina)
