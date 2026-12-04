def hanoi_solver(n):
    rods = [list(range(n, 0, -1)), [], []]
    states = [" ".join(str(rod) for rod in rods)]

    def move_disks(count, source, target, auxiliary):
        if count == 0:
            return
        move_disks(count - 1, source, auxiliary, target)
        target.append(source.pop())
        states.append(" ".join(str(rod) for rod in rods))
        move_disks(count - 1, auxiliary, target, source)

    move_disks(n, rods[0], rods[2], rods[1])
    return "\n".join(states)
    