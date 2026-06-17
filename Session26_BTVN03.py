from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id 
        self.name = name
        self.base_hp = base_hp
        self.base_atk = base_atk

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
        return NotImplemented
    
    def __radd__(self, other):
        if other == 0:
            return self.get_combat_power()
        return other + self.get_combat_power()
  
    def __gt__(self, other):
        if not isinstance(other, Champion):
            return NotImplemented
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus
    
    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus
    
class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power 

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power
    
champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 250)
]

def find_champion(champion_id):
    for champion in champion_pool:
        if champion.champion_id == champion_id:
            return champion
    return None

def display_champions():
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"{'Mã':<6} | {'Tên tướng':<20} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<17} | {'Chiến lực'}")
    print("-----------------------------------------------------------------------------------------------------")
    for champion in champion_pool:
        if isinstance(champion, Warrior):
            clan = "Warrior"
            individual_index = f"Armor: {champion.shield_bonus}"
        else:
            clan = "Mage"
            individual_index = f"Mana: {champion.ability_power}"
        print(f"{champion.champion_id:<6} | {champion.name:20} | {clan:<8} | {champion.base_hp:<5} | {champion.base_atk:<5} | {individual_index:<17} | {champion.get_combat_power():.0f}")
    print("-----------------------------------------------------------------------------------------------------")

def add_champion():
    print("\n--- THÊM QUÂN CỜ MỚI ---")
    champion_type = input("Chọn hệ (1-Warrior, 2-Mage): ")
    champion_id = input("Nhập mã tướng: ").strip().upper()
    if find_champion(champion_id):
        print("Mã tướng đã tồn tại!")
        return
    name = input("Nhập tên tướng: ")
    hp = int(input("Nhập HP: "))
    atk = int(input("Nhập ATK: "))
    if hp <= 0:
        hp = 100
    if atk <= 0:
        atk = 100
    if champion_type == "1":
        armor = int(input("Nhập Armor: "))
        champion = Warrior(champion_id, name, hp, atk, armor)
        champion_pool.append(champion)
        print("\nThêm tướng Warrior thành công!")
        print(f"Mã: {champion.champion_id} | Tên: {champion.name} | Chiến lực: {champion.get_combat_power():.0f}")
    elif champion_type == "2":
        mana = float(input("Nhập Mana: "))
        champion = Mage(champion_id, name, hp, atk, mana)
        champion_pool.append(champion)
        print("Thêm tướng Mage thành công!")
        print(f"Mã: {champion.champion_id} | Tên: {champion.name} | Chiến lực: {champion.get_combat_power():.0f}")
    else:
        print("Hệ không hợp lệ!")

def compare_champions():
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã thứ nhất: ").strip().upper()
    id2 = input("Nhập mã thứ hai: ").strip().upper()
    champion1 = find_champion(id1)
    champion2 = find_champion(id2)
    if not champion1:
        print(f"Mã tướng {id1} không hợp lệ!")
        return
    if not champion2:
        print(f"Mã tướng {id2} không hợp lệ!")
        return
    print("Thông tin so sánh:")
    clan1 = "Warrior" if isinstance(champion1, Warrior) else "Mage"
    clan2 = "Warrior" if isinstance(champion2, Warrior) else "Mage"
    print(f"{champion1.champion_id} - {champion1.name} | Hệ: {clan1} | Chiến lực: {champion1.get_combat_power():.0f}")
    print(f"{champion2.champion_id} - {champion2.name} | Hệ: {clan2} | Chiến lực: {champion2.get_combat_power():.0f}")
    if champion1 > champion2:
        print(f"Kết quả: {champion1.champion_id} - {champion1.name} mạnh hơn {champion2.champion_id} - {champion2.name}")
    else:
        print(f"Kết quả: {champion2.champion_id} - {champion2.name} mạnh hơn {champion1.champion_id} - {champion1.name}")

def team_combat_power():
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---")
    list_id = input("Nhập danh sách mã tướng: ")
    team = []
    for champion_id in list_id.split(","):
        champion_id = champion_id.strip().upper()
        champion = find_champion(champion_id)
        if champion:
            team.append(champion)
        else:
            print(f"Mã tướng {champion_id} không hợp lệ, bỏ qua!")
    total_combat_power = sum(team)
    print("Danh sách đội hình:")
    for index, champion in enumerate(team, start=1):
        print(f"{index}. {champion.champion_id} - {champion.name} | Chiến lực: {champion.get_combat_power():.0f}")
    print(f"Tổng chiến lực đội hình: {total_combat_power}")

while True:
    print("""
=== RIKKEI RPG - AUTO BATTLER ===
1. Hiển thị bể tướng
2. Thêm quân cờ
3. So sánh quân cờ
4. Tính chiến lực đội hình
5. Thoát
=================================""")
    try:
        choice = int(input("Chọn chức năng (1-5): "))
        if choice == 1:
            display_champions()
        elif choice == 2:
            add_champion()
        elif choice == 3:
            compare_champions()
        elif choice == 4:
            team_combat_power()
        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ!")
    except ValueError:
        print("Lựa chọn không hợp lệ!")
    