import alchemy
import alchemy.elements

print("=== Sacred Scroll Mastery ===\n")

print("Testing direct module access:")
print("alchemy.elements.create_fire():", alchemy.elements.create_fire())
print("alchemy.elements.create_water():", alchemy.elements.create_water())
print("alchemy.elements.create_earth():", alchemy.elements.create_earth())
print("alchemy.elements.create_air():", alchemy.elements.create_air())

print("\nTesting package-level access (controlled by __init__.py):")

for func in ["create_fire", "create_water", "create_earth", "create_air"]:
    try:
        result = getattr(alchemy, func)()
        print(f"alchemy.{func}():", result)
    except AttributeError:
        print(f"alchemy.{func}(): AttributeError - not exposed")

print("\nPackage metadata:")
print("Version:", alchemy.__version__)
print("Author:", alchemy.__author__)
