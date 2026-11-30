"""Symbolic plain hunt on four bells, not an acoustic or bell-handling model.

Source: https://www.barrowbells.org.uk/Training/TowerPlainHuntHandout.pdf
Figure 2 is the independent test oracle. Run test_hunt.py alongside this file.
"""


def course(n):
    if n != 4:
        raise ValueError('This small experiment models four bells only')
    row = list('1234')
    rows = [''.join(row)]
    for step in range(8):
        # Alternate crossing all pairs with holding the two end places.
        for place in range(step % 2, n - 1, 2):
            row[place], row[place + 1] = row[place + 1], row[place]
        rows.append(''.join(row))
    return rows


if __name__ == '__main__':
    print('\n'.join(course(4)))
