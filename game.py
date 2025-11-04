import random

ARENA_MIN_POSITION = 0.0
ARENA_MAX_POSITION = 20.0
PLAYER_START_POSITION_X = 0.0
AI_START_POSITION_X = 10.0
ATTACK_RANGE_METERS = 3.0

ATTACK_ZONES = [
    ("Head", 0.25, 50),
    ("Torso", 0.50, 30),
    ("Leg",  0.75, 20),
]

LOW_HP_DAMAGE_VALUES = {
    "Head": 35,
    "Torso": 20,
    "Leg":  10,
}

STAMINA_FULL = 50
STAMINA_COST_MOVE = 10
STAMINA_COST_ATTACK = 20
STAMINA_GAIN_REST = 25
STAMINA_GAIN_RETREAT_REST = 30
STAMINA_WARNING_LEVEL = 15


class Fighter:
    def __init__(self, name, hp=100, x=0.0, stamina=STAMINA_FULL):
        self.name = name
        self.hp = hp
        self.x = x
        self.stamina = stamina

    def is_alive(self):
        return self.hp > 0


def get_step_size_based_on_hp(hp):
    if hp < 40:
        return 1.0
    elif hp < 60:
        return 1.5
    return 2.0

def calculate_distance(fighter_a, fighter_b):
    return abs(fighter_a.x - fighter_b.x)

#clamping value
def clamp_value(value, min_value, max_value):
    return max(min_value, min(max_value, value))


def move_towards_target(actor, target):
    step_distance = get_step_size_based_on_hp(actor.hp)
    distance_to_target = calculate_distance(actor, target)

    if actor.x < target.x:
        move_amount = step_distance
        if move_amount > distance_to_target:
            move_amount = distance_to_target

        actor.x += move_amount

        if actor.x > target.x:
            actor.x = target.x
    else:
        move_amount = step_distance
        if move_amount > distance_to_target:
            move_amount = distance_to_target

        actor.x -= move_amount

        if actor.x < target.x:
            actor.x = target.x

    if actor.x < ARENA_MIN_POSITION:
        actor.x = ARENA_MIN_POSITION
    if actor.x > ARENA_MAX_POSITION:
        actor.x = ARENA_MAX_POSITION


def move_away_from_target(actor, target):
    step_distance = get_step_size_based_on_hp(actor.hp)

    if actor.x < target.x:
        actor.x -= step_distance

        if actor.x < ARENA_MIN_POSITION:
            actor.x = ARENA_MIN_POSITION

    else:
        actor.x += step_distance

        #arena sınırı asılırsa saga sabitle
        if actor.x > ARENA_MAX_POSITION:
            actor.x = ARENA_MAX_POSITION



def is_in_attack_range(attacker, defender):
    current_distance = calculate_distance(attacker, defender)
    return current_distance <= ATTACK_RANGE_METERS


def calculate_effective_damage(attacker, zone_name, base_damage):
    if attacker.hp < 50:
        return LOW_HP_DAMAGE_VALUES.get(zone_name, base_damage)
    return base_damage


def perform_attack(attacker, defender, zone_index, rng):
    zone_name, hit_chance, base_damage = ATTACK_ZONES[zone_index]
    actual_damage = calculate_effective_damage(attacker, zone_name, base_damage)

    random_roll = rng.random()
    did_hit = random_roll <= hit_chance

    if did_hit:
        damage_dealt = actual_damage
        defender.hp -= damage_dealt
        defender.hp = max(0, defender.hp)
    else:
        damage_dealt = 0

    return did_hit, damage_dealt, zone_name


def print_combat_state(player, ai, current_turn):
    distance_gap = calculate_distance(player, ai)
    info_notes = []

    if distance_gap <= ATTACK_RANGE_METERS:
        info_notes.append("Within range: you can attack.")
    else:
        info_notes.append("Out of range: move closer to attack.")

    if player.hp < 40:
        info_notes.append("You are injured — your movement is slower.")
    if ai.hp < 40:
        info_notes.append("Enemy is weakened — keep pressing.")
    if player.stamina < STAMINA_WARNING_LEVEL:
        info_notes.append("Your stamina is low — consider resting.")
    if ai.stamina < STAMINA_WARNING_LEVEL:
        info_notes.append("AI looks exhausted.")

    notes_str = " ".join(info_notes)

    print("\n" + "=" * 70)
    print("Turn:", current_turn, "| Distance:", round(distance_gap, 1), "m")
    print("-" * 70)
    print("Player [", player.name, "]  HP:", player.hp, " | ST:", player.stamina, "/", STAMINA_FULL,
          " | x:", round(player.x, 1), " | Step:", get_step_size_based_on_hp(player.hp), "m", sep="")
    print("AI     [", ai.name, "]  HP:", ai.hp, " | ST:", ai.stamina, "/", STAMINA_FULL,
          " | x:", round(ai.x, 1), " | Step:", get_step_size_based_on_hp(ai.hp), "m", sep="")
    print("-" * 70)
    print(notes_str)
    print("=" * 70)

