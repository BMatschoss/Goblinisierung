import random
import time
import sys

def slow_type(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

class Player:
    def __init__(self):
        self.level = 1
        self.exp = 0
        self.skill_points = 0
        self.skills = {
            "Präzision": 0,
            "Goblin-Wissen": 0,
            "Wahnsinnskontrolle": 0
        }

    def gain_exp(self, amount):
        self.exp += amount
        if self.exp >= self.level * 10:
            self.exp -= self.level * 10
            self.level += 1
            self.skill_points += 1
            slow_type(f"\n✨ LEVEL UP! Du bist jetzt Stufe {self.level}. Skillpunkt erhalten!")

    def spend_skill_point(self):
        if self.skill_points <= 0:
            slow_type("❌ Du hast keine Skillpunkte.")
            return
        print("\n🎯 Verfügbare Skills:")
        for i, (skill, value) in enumerate(self.skills.items(), 1):
            print(f"{i}. {skill} (Stufe {value})")
        choice = input(">> Wähle Skill zum Aufwerten: ")
        try:
            index = int(choice) - 1
            skill = list(self.skills.keys())[index]
            self.skills[skill] += 1
            self.skill_points -= 1
            slow_type(f"✅ {skill} auf Stufe {self.skills[skill]} erhöht.")
        except:
            slow_type("❌ Ungültige Auswahl.")

class Patient:
    def __init__(self, name):
        self.name = name
        self.fear = 0
        self.body_parts = {
            "Kopf": "Mensch",
            "Arme": "Mensch",
            "Beine": "Mensch",
            "Torso": "Mensch",
            "Augen": "Mensch",
            "Herz": "Mensch"
        }
        self.goblinized = 0
        self.mutated = 0
        self.insanity = 0
        self.alive = True
        self.events = []

    def is_fully_transformed(self):
        return self.goblinized == len(self.body_parts)

    def status(self):
        print(f"\n📋 STATUS VON {self.name}:")
        for part, state in self.body_parts.items():
            print(f" - {part}: {state}")
        goblinometer = int((self.goblinized / len(self.body_parts)) * 100)
        print(f"\n🧪 GOBLINOMETER: {goblinometer}%")
        print(f"🧠 WAHNSINN: {self.insanity}/10")
        print(f"😱 ANGST: {self.fear}/10")
        if not self.alive:
            print("☠️  Der Patient ist tot.")
GOBLIN_TEILE = {
    "Kopf": "Goblin-Schädel",
    "Arme": "Grünfleisch-Extremitäten",
    "Beine": "Krummbeinige Läufer",
    "Torso": "Goblin-Wanst",
    "Augen": "Glühaugen",
    "Herz": "Seelenfaules Herz"
}

def transplant(player, patient, part):
    if patient.body_parts[part] != "Mensch":
        slow_type(f">> {part} ist bereits verändert ({patient.body_parts[part]}).")
        return

    slow_type(f"\n🧷 Beginne Transplantation von {part}...")
    time.sleep(1)

    # Entscheidungen: Risiko oder Sicherheit?
    print("⚖️  Wähle deine OP-Methode:")
    print(" 1. Standard (normales Risiko)")
    print(" 2. Aggressiv (mehr Risiko, mehr XP)")
    print(" 3. Vorsichtig (weniger Risiko, weniger XP)")
    method = input(">> Wahl: ")

    base_success = 0.5
    xp_gain = 3

    if method == "2":
        base_success += 0.1
        xp_gain += 3
    elif method == "3":
        base_success -= 0.1
        xp_gain -= 1

    # Skillboni
    base_success += player.skills["Präzision"] * 0.05
    insanity_risk = 0.2 - player.skills["Wahnsinnskontrolle"] * 0.03

    outcome = random.choices(
        ["Erfolg", "Mutation", "Fehlschlag", "Wahnsinn"],
        weights=[
            base_success * 100,
            25,
            15,
            insanity_risk * 100
        ],
        k=1
    )[0]

    time.sleep(1)

    if outcome == "Erfolg":
        patient.body_parts[part] = "Goblin"
        patient.goblinized += 1
        slow_type(f"✅ Erfolgreich: {part} ist jetzt ein {GOBLIN_TEILE[part]}")
        player.gain_exp(xp_gain)
    elif outcome == "Mutation":
        patient.body_parts[part] = "Mutiert"
        patient.mutated += 1
        patient.insanity += 1
        slow_type("⚠️ Mutation! Das Teil lebt... aber auf seine eigene Art.")
    elif outcome == "Fehlschlag":
        slow_type("💥 Komplikation! Der Patient verblutet!")
        patient.alive = False
    elif outcome == "Wahnsinn":
        patient.body_parts[part] = "Wahnsinnig"
        patient.insanity += 3
        patient.fear += 3
        slow_type("🧠 Der Körper schreit. Der Geist bricht. Wahnsinn breitet sich aus!")

    # Eventchance
    event_chance = random.randint(1, 10)
    if event_chance == 10:
        trigger_random_event(patient)

def trigger_random_event(patient):
    events = [
        "Ein Fluch des Goblin-Gottes greift in die OP ein!",
        "Das Licht flackert. Ein uralter Goblingeist erscheint.",
        "Der Patient beginnt in uralten Zungen zu sprechen.",
        "Ein Goblin-Ei fällt aus der OP-Decke.",
        "Deine Hände beginnen grün zu leuchten – seltsam..."
    ]
    event = random.choice(events)
    patient.events.append(event)
    slow_type(f"\n🔮 SELTSAMES EREIGNIS: {event}")

def check_endings(player, patient):
    slow_type("\n🔚 OP abgeschlossen.")
    patient.status()

    if not patient.alive:
        slow_type("☠️ Der Patient starb. Die Goblinrat wird nicht zufrieden sein...")
    elif patient.insanity >= 10:
        slow_type("💀 Wahnsinn! Der Patient erwacht – aber nicht als Goblin...")
    elif patient.is_fully_transformed():
        if player.level >= 3:
            slow_type("👑 DU HAST DEN ERSTEN OBERGOBLIN ERSCHAFFEN! Ruhm für Goblog!")
        else:
            slow_type("✅ Ein vollständiger Goblin wurde erschaffen. Die Umwandlung war ein Erfolg.")
    else:
        slow_type("🤷 Etwas dazwischen... Vielleicht ein Fehler?")

    if patient.events:
        print("\n📜 Unerklärliche Ereignisse während der OP:")
        for e in patient.events:
            print(f" - {e}")

def game():
    slow_type("🧠 Willkommen bei GOBLINISIERUNG – ULTRA DELUXE 👨‍⚕️", 0.02)
    player = Player()
    name = input("👤 Name des Patienten: ")
    patient = Patient(name)

    while patient.alive and not patient.is_fully_transformed():
        patient.status()
        print(f"\n🧪 {player.exp} XP | 🎖️ Stufe {player.level} | 💠 Skillpunkte: {player.skill_points}")
        print("1. Transplantation")
        print("2. Skillpunkt verwenden")
        print("0. Operation beenden")
        action = input(">> Deine Wahl: ")

        if action == "1":
            parts = list(patient.body_parts.keys())
            print("\n🔍 Wähle Körperteil:")
            for i, part in enumerate(parts, 1):
                print(f" {i}. {part} ({patient.body_parts[part]})")
            choice = input(">> Teil #: ")
            try:
                index = int(choice) - 1
                if 0 <= index < len(parts):
                    transplant(player, patient, parts[index])
                else:
                    slow_type("❌ Ungültige Auswahl.")
            except:
                slow_type("❌ Fehlerhafte Eingabe.")
        elif action == "2":
            player.spend_skill_point()
        elif action == "0":
            break
        else:
            slow_type("❌ Unbekannte Aktion.")

    check_endings(player, patient)

if __name__ == "__main__":
    game()
