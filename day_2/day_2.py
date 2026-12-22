
available_Letters = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


sequence = "ryyyyrooroogoyorgvgggvryrrrgoggrrgrrgvrgryrgyryvgyoyyvvooggoryyvvgggvyyyyyrgvroyorrrggrrryrggrygrrorgrggrgrvgrvyvogyrrvvoyrorgyrryrooroogyvrvogvrvryvyvroroorggoyoyoygrvyvrvgyggoggrgyoggyooyryvvygyovorrryvyygyvggrggrrgyggvvrrrgrgyyrogyvovgrrrrggrggoyyrgryrrgrrryyygvrgvvovovyyovrgyoyrrvrgrvrrrrrrorgyrvvrggryrryvgvrgyrvgrvoyovyvgrorrygrrvrovgyrvorovvggyrgovyryvryyyyrrgovrygovvgorvgoryrrygooygvgyrgyvgryyovrryyrvooogrrgygogyrvyvrrgrvrgvrrgrgryyyyroyrvvvorggovyyyrorrvgygggrvryyyoyrggrrrvrgvroyggrrgvororyryooroygyroovyyrvyvyyrrgvvggoyrooyogoyyoyrryrorrrgrgvgvgyogvgorvrvyrgooyyoyyrgyyygrvryrrvgvrrggyvrrvrvgoyyyvgoyvoyryyovrryyyovvvygoggvoygyoovoyoyyovrgrrvrgggrygggvyvvygvgrgvgroygyoyyrrorrroroyoygvvgrrgoyyryvvgyvrovgrogyvryrovovvyorgygvyrvvgryygyygoygryroryyrgovyvvvgroggrygyryyyyygygyyvyorgryyrvggrorgyvoggyrgrrrggyovgvvgyyyyogyroygygvryyrygyrovrryooovygvgryrgrroyyrggvggrgrgvgryroyvgoyvrgyroyygyggrryygrorygrgyorvgoogyyvgggrvrrrrrvvygvryyrryggryogyyrygygyvoyvvvvoggoggryryyrvyrygrorrryyrrrogggyyogyrgvyyryyvryryrryyvgrgvvovorrrgyrgygrvygryyrorvgoryrovyrgryrooorrygvgyggr"


def day_2_part1(sequence: str) -> int:

    move: int = 0
    total_moves: int = 0

    for current, next in zip(sequence, sequence[1:]):
        current_letter = available_Letters[current]
        next_letter = available_Letters[next]

        if current_letter >= next_letter:
            move = 6 - (current_letter - next_letter)
        else:
            move = abs(current_letter - next_letter)

        total_moves = total_moves + move

    return total_moves


print(day_2_part1(sequence))


def day_2_part2(sequence: str) -> int:

    sort_order = "rvbgyo"

    sorted_sequence = "".join(sorted(sequence, key=sort_order.index))

    move: int = 0
    total_moves: int = 0

    for current, next in zip(sorted_sequence, sorted_sequence[1:]):
        current_letter = available_Letters[current]
        next_letter = available_Letters[next]

        if current_letter >= next_letter:
            move = 6 - (current_letter - next_letter)
        else:
            move = abs(current_letter - next_letter)

        total_moves = total_moves + move

    return total_moves


print(day_2_part2(sequence))