from abc import ABC, abstractmethod


class Champion():
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name

        # Edge Case 2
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

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()

        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()

        return NotImplemented


class Warrior(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


def find_champion(champion_pool, champion_id):
    for champion in champion_pool:
        if champion.champion_id.upper() == champion_id.upper():
            return champion
    return None


def show_champions(champion_pool):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(
        f"{'Mã':<8}{'Tên tướng':<25}{'Hệ':<12}"
        f"{'HP':<10}{'ATK':<10}{'Chỉ số riêng':<20}{'Chiến lực'}"
    )
    print("-" * 95)

    for champion in champion_pool:
        if isinstance(champion, Warrior):
            role = "Warrior"
            special = f"Armor: {champion.shield_bonus}"
        else:
            role = "Mage"
            special = f"AP: {champion.ability_power}"

        print(
            f"{champion.champion_id:<8}"
            f"{champion.name:<25}"
            f"{role:<12}"
            f"{champion.base_hp:<10}"
            f"{champion.base_atk:<10}"
            f"{special:<20}"
            f"{champion.get_combat_power():.0f}"
        )

    print("-" * 95)


def add_champion(champion_pool):
    print("\n1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ tướng: ")

    champion_id = input("Nhập mã tướng: ").strip().upper()


    if find_champion(champion_pool, champion_id):
        print("Mã tướng đã tồn tại!")
        return

    name = input("Nhập tên tướng: ").strip()
    hp = int(input("Nhập HP: "))
    atk = int(input("Nhập ATK: "))

    if choice == "1":
        armor = int(input("Nhập Armor: "))

        champion = Warrior(
            champion_id,
            name,
            hp,
            atk,
            armor
        )

    elif choice == "2":
        ap = float(input("Nhập Ability Power: "))

        champion = Mage(champion_id, name, hp, atk, ap)

    else:
        print("Lựa chọn không hợp lệ!")
        return

    champion_pool.append(champion)

    print("\nThêm tướng thành công!")
    print(
        f"Mã: {champion.champion_id} | "
        f"Tên: {champion.name} | "
        f"Chiến lực: {champion.get_combat_power():.0f}"
    )


def compare_champions(champion_pool):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")

    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

    champion1 = find_champion(champion_pool, id1)
    champion2 = find_champion(champion_pool, id2)

    # Edge Case 3
    if not champion1:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if not champion2:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    print(
        f"{champion1.champion_id} - {champion1.name}"
        f" | Chiến lực: {champion1.get_combat_power():.0f}"
    )

    print(
        f"{champion2.champion_id} - {champion2.name}"
        f" | Chiến lực: {champion2.get_combat_power():.0f}"
    )

    if champion1 > champion2:
        print(
            f"\nKết quả: {champion1.champion_id} - "
            f"{champion1.name} mạnh hơn."
        )
    elif champion2 > champion1:
        print(
            f"\nKết quả: {champion2.champion_id} - "
            f"{champion2.name} mạnh hơn."
        )
    else:
        print("\nHai tướng có chiến lực ngang nhau.")


def calculate_team_power(champion_pool):
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---")

    ids = input(
        "Nhập danh sách mã tướng (cách nhau bởi dấu phẩy): "
    ).split(",")

    team = []

    for champion_id in ids:
        champion_id = champion_id.strip().upper()

        champion = find_champion(
            champion_pool,
            champion_id
        )

        if champion:
            team.append(champion)
        else:
            print(
                f"Mã tướng {champion_id} "
                f"không hợp lệ, bỏ qua!"
            )

    if not team:
        print("Đội hình trống!")
        return

    print("\nDanh sách đội hình:")

    for index, champion in enumerate(team, start=1):
        print(
            f"{index}. "
            f"{champion.champion_id} - "
            f"{champion.name}"
            f" | Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

    total_power = sum(team)

    print(f"\nTổng chiến lực đội hình: {total_power:.0f}")


champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
]

def main():
    while True:
        choice = input("""
===== RIKKEI RPG AUTO-BATTLER =====
1. Hiển thị bể tướng
2. Thêm quân cờ mới
3. So sánh 2 quân cờ
4. Tính tổng chiến lực đội hình
5. Thoát chương trình
Chọn chức năng (1-5): 
""")

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ")

        match choice:
            case "1":
                show_champions(champion_pool)

            case "2":
                add_champion(champion_pool)

            case "3":
                compare_champions(champion_pool)

            case "4":
                calculate_team_power(champion_pool)

            case "5":
                print("\nCảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()