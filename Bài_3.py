import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def display_matches(match_list):
    """
    In danh sach tran dau va ket qua ra man hinh duoi dang bang can le thong ke.
    
    Args:
        match_list (list): Danh sach cac dictionary chua thong tin tran dau.
    """
    if not match_list:
        print("\nHiện chưa có trận đấu nào trong hệ thống.")
        logging.info("User viewed the match list.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<9} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | Trạng thái")
    print("-" * 70)
    
    for match in match_list:
        try:
            match_id = match["match_id"]
            team_a = match["team_a"]
            team_b = match["team_b"]
            score_a = match["score_a"]
            score_b = match["score_b"]
            status = match["status"]
            print(f"{match_id:<9} | {team_a:<15} | {team_b:<15} | {score_a}-{score_b:<5} | {status}")
        except KeyError as e:
            logging.error(f"Missing key in match dictionary: {e}")
            
    logging.info("User viewed the match list.")

def add_match(match_list):
    """
    Tiep nhan thong tin hop le tu ban phim va khoi tao tran dau moi vao he thong.
    
    Args:
        match_list (list): Danh sach cac dictionary chua thong tin tran dau.
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    
    if not match_id:
        print("\nMã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    for match in match_list:
        if match.get("match_id") == match_id:
            print(f"\nLỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("\nTên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def update_score(match_list):
    """
    Cap nhat ty so ghi nhan cho tran dau duoc chi dinh kem theo bay loi nhap lieu ngat ngu.
    
    Args:
        match_list (list): Danh sach cac dictionary chua thong tin tran dau.
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for match in match_list:
        if match.get("match_id") == match_id:
            target_match = match
            break
            
    if not target_match:
        print(f"\nKhông tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    while True:
        try:
            score_a_input = input("Nhập điểm Đội A: ").strip()
            score_a = int(score_a_input)
            if score_a < 0:
                print("\nĐiểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score_a}")
                continue
            break
        except ValueError as e:
            print("\nĐiểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

    while True:
        try:
            score_b_input = input("Nhập điểm Đội B: ").strip()
            score_b = int(score_b_input)
            if score_b < 0:
                print("\nĐiểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score_b}")
                continue
            break
        except ValueError as e:
            print("\nĐiểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

    status = "Completed"
    if score_a == 0 and score_b == 0:
        confirm = input("\nTỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm != 'y':
            status = "Pending"

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = status
    
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")

def determine_winner(match):
    """
    Phan tich du lieu thong tin tran dau de xac dinh doi gianh chien thang hoac hoa.
    
    Args:
        match (dict): Dictionary chua du lieu thong tin mot tran dau chi dinh.
        
    Returns:
        str: Ten doi thang cuoc, hoac 'Draw', hoac 'Not Started'.
    """
    if match.get("status") == "Pending":
        return "Not Started"
    
    try:
        score_a = match["score_a"]
        score_b = match["score_b"]
        team_a = match["team_a"]
        team_b = match["team_b"]
    except KeyError as e:
        logging.error(f"Key missing during winner determination: {e}")
        return "Data Error"
    
    if score_a > score_b:
        return team_a
    elif score_b > score_a:
        return team_b
    else:
        return "Draw"

def generate_report(match_list):
    """
    Quet toan bo danh sach va trich xuat phan tich bao cao thong ke thu duoc.
    
    Args:
        match_list (list): Danh sach cac dictionary chua thong tin tran dau.
    """
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_count = 0
    
    for match in match_list:
        if match.get("status") == "Completed":
            winner = determine_winner(match)
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
            completed_count += 1
            
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
        
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report.")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_matches(matches)
            case "2":
                add_match(matches)
            case "3":
                update_score(matches)
            case "4":
                generate_report(matches)
            case "5":
                print("Đã thoát hệ thống.")
                logging.info("System shutdown and exited.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-5.")
                logging.warning("Invalid menu choice selected")

if __name__ == "__main__":
    main()