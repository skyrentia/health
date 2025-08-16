health = 50
maxhealth = 100
damage = 20
healing = 60
level = 0
maxlevel = 20
xp = 0
enemies = 0
kills = 40
counter = 0


def leveling():
    global xp
    global level
    if xp >= 100:
        level = level + 1
        xp = xp - 100

def xpgain():
    global xp
    if enemies == 0:
        xp = xp + 50
    if kills > 0:
        xp = xp + 20 * kills
xpgain()
    

def Maxlevel():
    global level
    if level > maxlevel:
        level = maxlevel
Maxlevel()

def Level():
    global maxhealth
    maxhealth = maxhealth + 10 * level
Level()

def Hurt():
    global health
    health = health - damage
    if health <= 0:
        print("Game over")
Hurt()

def Heal():
    global health
    health = health + healing
    if health > maxhealth:
        health = maxhealth
Heal()

while counter < 21:
    counter += 1
    leveling()


print("Player level:",level)
print("Player xp:",xp)
print("Damage taken:",damage)
print("Healing received:",healing)


