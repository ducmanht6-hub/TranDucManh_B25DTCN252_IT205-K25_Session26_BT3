from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name

        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other

 
    def __radd__(self, other):
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()

        return NotImplemented

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk,shield_bonus):
        super().__init__(champion_id, name, base_hp,base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus

class Mage(Champion):
    def __init__(self,champion_id,name,base_hp,base_atk,ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
]

def find_champion(champion_id):
    for champ in champion_pool:
        if champ.champion_id.upper() == champion_id.upper():
            return champ
    return None

#chức năng 1
def show_champion_pool():
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    print(
        f"{'Mã':<8} | {'Tên tướng':<20} | {'Hệ':<8} | "
        f"{'HP':<6} | {'ATK':<6} | {'Chỉ số riêng':<20} | {'Chiến lực'}"
    )

    print("-" * 100)

    for champ in champion_pool:

        if isinstance(champ, Warrior):
            role = "Warrior"
            stat = f"Armor: {champ.shield_bonus}"

        else:
            role = "Mage"
            stat = f"Mana: {champ.ability_power}"

        print(
            f"{champ.champion_id:<8} | "
            f"{champ.name:<20} | "
            f"{role:<8} | "
            f"{champ.base_hp:<6} | "
            f"{champ.base_atk:<6} | "
            f"{stat:<20} | "
            f"{champ.get_combat_power():.0f}"
        )

#chức năng 2
def add_champion():

    choice = input("\nChọn hệ (1-Warrior, 2-Mage): ")

    champion_id = input("Nhập mã tướng: ").strip()

    if find_champion(champion_id):
        print("Lỗi: Mã tướng đã tồn tại!")
        return

    name = input("Nhập tên tướng: ")

    hp = int(input("Nhập HP: "))
    atk = int(input("Nhập ATK: "))

    if choice == "1":

        armor = int(input("Nhập Armor: "))

        champ = Warrior(champion_id, name, hp, atk, armor)

        champion_pool.append(champ)

        print("\nThêm Warrior thành công!")
        print(
            f"Mã: {champ.champion_id} | "
            f"Tên: {champ.name} | "
            f"Chiến lực: {champ.get_combat_power():.0f}"
        )

    elif choice == "2":

        ap = float(input("Nhập Ability Power: "))

        champ = Mage(champion_id, name, hp, atk,ap)

        champion_pool.append(champ)

        print("\nThêm Mage thành công!")
        print(
            f"Mã: {champ.champion_id} | "
            f"Tên: {champ.name} | "
            f"Chiến lực: {champ.get_combat_power():.0f}"
        )

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

#chức năng 3
def compare_champions():

    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")

    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")

    c1 = find_champion(id1)
    c2 = find_champion(id2)

    if not c1:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if not c2:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    print(
        f"{c1.champion_id} - {c1.name}"
        f" | Chiến lực: {c1.get_combat_power():.0f}"
    )

    print(
        f"{c2.champion_id} - {c2.name}"
        f" | Chiến lực: {c2.get_combat_power():.0f}"
    )

    if c1 > c2:
        print(
            f"Kết quả: {c1.champion_id} - "
            f"{c1.name} mạnh hơn."
        )
    else:
        print(
            f"Kết quả: {c2.champion_id} - "
            f"{c2.name} mạnh hơn."
        )

#chức năng 4
def calculate_team_power():

    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---")

    ids = input("Nhập danh sách mã tướng: ").split(",")

    total_power = 0

    print("\nDanh sách đội hình:")

    count = 1

    for champion_id in ids:

        champion_id = champion_id.strip()

        champ = find_champion(champion_id)

        if not champ:
            print(
                f"Mã tướng {champion_id} "
                f"không hợp lệ, bỏ qua!"
            )
            continue

        print(
            f"{count}. {champ.champion_id} - "
            f"{champ.name}"
            f" | Chiến lực: "
            f"{champ.get_combat_power():.0f}"
        )

        total_power += champ
        count += 1

    print(
        f"\nTổng chiến lực đội hình: "
        f"{total_power:.0f}"
    )

def main():

    while True:

        print("\n===== RIKKEI RPG =====")
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực đội hình")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                show_champion_pool()
            case "2":
                add_champion()
            case "3":
                compare_champions()
            case "4":
                calculate_team_power()
            case "5":
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")


if __name__ == "__main__":
    main()