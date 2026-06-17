class Champion:
    def __init__(self, champion_id, name, base_hp, base_atk):
        if type(self) is Champion:
            raise TypeError("Không thể khởi tạo trực tiếp lớp trừu tượng Champion!")
        self.champion_id = champion_id
        self.name = name
        self.base_hp = int(base_hp) if int(base_hp) > 0 else 100
        self.base_atk = int(base_atk) if int(base_atk) > 0 else 100

    def calculate_skill_damage(self):
        raise NotImplementedError("Lớp con bắt buộc phải ghi đè phương thức calculate_skill_damage!")

    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        elif isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented


class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = int(shield_bonus)

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = float(ability_power)

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


def display_pool(pool):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"{'Mã':<8} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực'}")
    print("-" * 85)
    for c in pool.values():
        if isinstance(c, Warrior):
            sys_type = "Warrior"
            spec_info = f"Armor: {c.shield_bonus}"
        else:
            sys_type = "Mage"
            spec_info = f"AP: {c.ability_power}"
        
        print(f"{c.champion_id:<8} | {c.name:<18} | {sys_type:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {spec_info:<15} | {c.get_combat_power():.0f}")
    print("-" * 85)


def add_champion(pool):
    print("\n--- TẠO TƯỚNG MỚI ---")
    print("1. Chiến binh (Warrior)")
    print("2. Pháp sư (Mage)")
    choice = input("Chọn hệ tướng (1-2): ").strip()
    
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ!")
        return

    c_id = input("Nhập mã tướng: ").strip()
    if c_id in pool:
        print(f"Lỗi: Mã tướng [{c_id}] đã tồn tại trong bể tướng!")
        return

    name = input("Nhập tên tướng: ").strip()
    hp = input("Nhập HP: ").strip()
    atk = input("Nhập ATK: ").strip()

    try:
        hp = int(hp)
        atk = int(atk)
    except ValueError:
        print("Chỉ số HP và ATK phải là số nguyên!")
        return

    if choice == "1":
        armor = input("Nhập Armor: ").strip()
        try:
            armor = int(armor)
        except ValueError:
            print("Chỉ số Armor phải là số nguyên!")
            return
        new_champ = Warrior(c_id, name, hp, atk, armor)
        pool[c_id] = new_champ
        print(f"\nThêm tướng Warrior thành công!")
        print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")
        
    elif choice == "2":
        ap = input("Nhập Hệ số phép thuật (AP): ").strip()
        try:
            ap = float(ap)
        except ValueError:
            print("Chỉ số AP phải là số thập phân!")
            return
        new_champ = Mage(c_id, name, hp, atk, ap)
        pool[c_id] = new_champ
        print(f"\nThêm tướng Mage thành công!")
        print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")


def compare_champions(pool):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip()
    id2 = input("Nhập mã tướng thứ hai: ").strip()

    if id1 not in pool:
        print(f"Mã tướng [{id1}] không hợp lệ, bỏ qua!")
        return
    if id2 not in pool:
        print(f"Mã tướng [{id2}] không hợp lệ, bỏ qua!")
        return

    c1 = pool[id1]
    c2 = pool[id2]

    type1 = "Warrior" if isinstance(c1, Warrior) else "Mage"
    type2 = "Warrior" if isinstance(c2, Warrior) else "Mage"

    print("Thông tin so sánh:")
    print(f"{c1.champion_id} - {c1.name} | Hệ: {type1:<7} | Chiến lực: {c1.get_combat_power():.0f}")
    print(f"{c2.champion_id} - {c2.name} | Hệ: {type2:<7} | Chiến lực: {c2.get_combat_power():.0f}")

    if c1 > c2:
        print(f"Kết quả: {c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
    elif c2 > c1:
        print(f"Kết quả: {c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
    else:
        print("Kết quả: Hai quân cờ có sức mạnh ngang nhau.")


def calculate_team_power(pool):
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    ids = [idx.strip() for idx in raw_input.split(",") if idx.strip()]

    valid_champions = []
    for c_id in ids:
        if c_id in pool:
            valid_champions.append(pool[c_id])
        else:
            print(f"Mã tướng [{c_id}] không hợp lệ, bỏ qua!")

    if not valid_champions:
        print("Không có tướng hợp lệ nào trong đội hình để tính toán!")
        return

    print("Danh sách đội hình:")
    for index, c in enumerate(valid_champions, 1):
        print(f"{index}. {c.champion_id} - {c.name} | Chiến lực: {c.get_combat_power():.0f}")

    total_power = sum(valid_champions)
    print(f"Tổng chiến lực đội hình: {total_power:.0f}")


def main():
    champion_pool = {
        "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
    }

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH AUTO-BATTLER =====")
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực Đội Hình Ra Sân")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_pool(champion_pool)
        elif choice == "2":
            add_champion(champion_pool)
        elif choice == "3":
            compare_champions(champion_pool)
        elif choice == "4":
            calculate_team_power(champion_pool)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5.")

if __name__ == "__main__":
    main()