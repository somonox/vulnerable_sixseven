import socket

def start_target_server():
    # 내부망 전체에서 오는 연결을 수신하기 위해 0.0.0.0 바인딩
    host = '0.0.0.0'
    port = 8080
    
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # 포트 재사용 설정 (테스트 시 바인딩 에러 방지)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    server_socket.bind((host, port))
    server_socket.listen(1)
    
    print(f"[*] [Target] Listening on all interfaces (port {port})...")
    print("[*] [Target] Waiting for lateral movement proof...")
    
    try:
        conn, addr = server_socket.accept()
        print(f"\n[★ CRITICAL] Lateral Movement Detected!")
        print(f"[★ CRITICAL] Connection successfully established from Attacker IP: {addr[0]}")
        
        # 연결 성공 메시지 전송 후 종료
        conn.sendall(b"PoC Success: Lateral Movement achieved.\n")
        conn.close()
    except KeyboardInterrupt:
        print("\n[*] Server stopped.")
    finally:
        server_socket.close()

if __name__ == "__main__":
    start_target_server()