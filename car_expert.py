import collections
import collections.abc

# Fix for Python 3.10+ compatibility with experta
collections.Mapping = collections.abc.Mapping
collections.MutableMapping = collections.abc.MutableMapping

from experta import KnowledgeEngine, Rule, Fact, MATCH, NOT, DefFacts

# ─────────────────────────────────────────────
# Fact classes
# ─────────────────────────────────────────────

class Symptom(Fact):
    """Represents a symptom reported by the user."""
    pass

class Diagnosis(Fact):
    """Represents a diagnosis produced by the engine."""
    pass

# ─────────────────────────────────────────────
# Knowledge Engine
# ─────────────────────────────────────────────

class CarTroubleshooter(KnowledgeEngine):

    # ── Rule 1: Engine won't start + no sound → Dead battery
    @Rule(Symptom(engine_starts=False, noise="none"))
    def dead_battery(self):
        print("\n🔋 DIAGNOSIS: Your battery is likely DEAD.")
        print("   ➤ Solution: Jump-start the car or replace the battery.")
        self.declare(Diagnosis(found=True))

    # ── Rule 2: Engine won't start + clicking sound → Starter motor
    @Rule(Symptom(engine_starts=False, noise="clicking"))
    def bad_starter(self):
        print("\n⚙️  DIAGNOSIS: The STARTER MOTOR may be faulty.")
        print("   ➤ Solution: Have the starter motor inspected or replaced.")
        self.declare(Diagnosis(found=True))

    # ── Rule 3: Engine starts + smoke is black → Rich fuel mixture
    @Rule(Symptom(engine_starts=True, smoke="black"))
    def rich_fuel_mixture(self):
        print("\n💨 DIAGNOSIS: BLACK smoke indicates a RICH FUEL MIXTURE.")
        print("   ➤ Solution: Check the air filter and fuel injectors.")
        self.declare(Diagnosis(found=True))

    # ── Rule 4: Engine starts + smoke is white → Coolant leak
    @Rule(Symptom(engine_starts=True, smoke="white"))
    def coolant_leak(self):
        print("\n💧 DIAGNOSIS: WHITE smoke suggests a COOLANT LEAK or blown head gasket.")
        print("   ➤ Solution: Check coolant levels and inspect the head gasket.")
        self.declare(Diagnosis(found=True))

    # ── Rule 5: Engine starts + overheating → Cooling system problem
    @Rule(Symptom(engine_starts=True, overheating=True))
    def cooling_problem(self):
        print("\n🌡️  DIAGNOSIS: The COOLING SYSTEM is likely failing.")
        print("   ➤ Solution: Check the radiator, coolant level, and water pump.")
        self.declare(Diagnosis(found=True))

    # ── Rule 6: Engine starts + brake noise → Worn brake pads
    @Rule(Symptom(engine_starts=True, brake_noise=True))
    def worn_brakes(self):
        print("\n🛑 DIAGNOSIS: WORN BRAKE PADS detected.")
        print("   ➤ Solution: Replace brake pads immediately — safety risk!")
        self.declare(Diagnosis(found=True))

    # ── Rule 7: Engine starts + steering is hard → Power steering issue
    @Rule(Symptom(engine_starts=True, hard_steering=True))
    def power_steering_issue(self):
        print("\n🔧 DIAGNOSIS: POWER STEERING failure.")
        print("   ➤ Solution: Check power steering fluid or inspect the pump.")
        self.declare(Diagnosis(found=True))

    # ── Fallback rule: no diagnosis was found
    @Rule(NOT(Diagnosis(found=True)), salience=-10)
    def no_diagnosis(self):
        print("\n❓ DIAGNOSIS: Could not identify a specific problem.")
        print("   ➤ Solution: Please visit a mechanic for a full inspection.")


# ─────────────────────────────────────────────
# Helper: ask yes/no questions
# ─────────────────────────────────────────────

def ask_yes_no(question):
    while True:
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        elif answer in ("no", "n"):
            return False
        else:
            print("  Please type 'yes' or 'no'.")


# ─────────────────────────────────────────────
# Main program
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("   🚗 CAR TROUBLESHOOTER - Expert System")
    print("=" * 50)

    # Gather symptoms from the user
    engine_starts = ask_yes_no("\n1. Does the engine start?")

    if not engine_starts:
        # Ask about noise only if engine doesn't start
        noise_input = input("2. Do you hear any noise when you try? (none/clicking/grinding): ").strip().lower()
        if noise_input not in ("none", "clicking", "grinding"):
            noise_input = "none"
        symptom = Symptom(engine_starts=False, noise=noise_input)
    else:
        # Engine starts — ask about other symptoms
        smoke_input = input("2. Do you see smoke? (none/black/white): ").strip().lower()
        if smoke_input not in ("none", "black", "white"):
            smoke_input = "none"
        overheating   = ask_yes_no("3. Is the engine overheating?")
        brake_noise   = ask_yes_no("4. Do you hear noise when braking?")
        hard_steering = ask_yes_no("5. Is the steering wheel hard to turn?")

        symptom = Symptom(
            engine_starts=True,
            smoke=smoke_input,
            overheating=overheating,
            brake_noise=brake_noise,
            hard_steering=hard_steering
        )

    # Run the expert system
    engine = CarTroubleshooter()
    engine.reset()
    engine.declare(symptom)
    engine.run()

    print("\n" + "=" * 50)
