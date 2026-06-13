import os
import time
import random
import shutil

# Mengaktifkan dukungan ANSI Escape Characters untuk Windows Command Prompt
if os.name == 'nt':
    os.system('')

def hide_cursor():
    # Menyembunyikan kursor berkedip bawaan terminal
    print('\033[?25l', end='')

def show_cursor():
    # Menampilkan kembali kursor saat program selesai
    print('\033[?25h', end='')

def move_cursor_top_left():
    # Memindahkan kursor ke pojok kiri atas TANPA menghapus layar (mencegah kedip)
    print('\033[H', end='')

def clear_screen_completely():
    # Membersihkan layar sepenuhnya secara halus
    print('\033[2J\033[H', end='')

def main():
    # Format: (Lirik, Durasi muncul dalam detik)
    lyrics = [
        ("So, what if I call", 4),
        ("And you pick up the phone?", 5),
        ("And I use this holiday to make my way to your ghost", 9),
        ("Oh, what if you're lonely", 5),
        ("And you know I am too?", 4),
        ("And I get the chance to say", 3),
        ('"Merry Christmas, I miss you"', 5),
        ("I miss you", 5)
    ]

    hide_cursor()
    
    try:
        clear_screen_completely()
        
        # Mengambil ukuran layar terminal saat ini agar pas
        term_size = shutil.get_terminal_size()
        width = term_size.columns
        height = term_size.lines

        # Menampilkan teks intro
        print("\n" * (height // 2))
        print("✦ MERRY CHRISTMAS, I MISS YOU ✦".center(width))
        time.sleep(2.5)

        # Loop utama lirik
        for lyric, duration in lyrics:
            start_time = time.time()
            clear_screen_completely() 

            while time.time() - start_time < duration:
                # Update ukuran terminal secara real-time jika jendela di-resize
                term_size = shutil.get_terminal_size()
                width = term_size.columns
                height = term_size.lines
                
                move_cursor_top_left()

                # BUFFERING: Kita buat seluruh tampilan frame di memori terlebih dahulu
                frame = ""
                
                # Membuat efek background bintang (disesuaikan dengan tinggi terminal)
                # Dikurangi 3 baris untuk memberi ruang teks lirik di bawah
                for _ in range(height - 3):
                    line = ""
                    for _ in range(width):
                        if random.random() < 0.03:  
                            line += random.choice(['*', '.', '+'])
                        else:
                            line += " "
                    frame += line + "\n"

                # Tambahkan lirik tepat di bagian bawah animasi bintang
                frame += "\n"
                frame += lyric.center(width)
                
                # Print seluruh frame DALAM SATU WAKTU agar animasi mulus tanpa kedip
                print(frame, end='', flush=True)

                time.sleep(0.15)

        # Efek outro
        time.sleep(1)
        clear_screen_completely()
        print("\n" * (height // 2))
        print("✦".center(width))
        time.sleep(1)
        clear_screen_completely()
        
    except KeyboardInterrupt:
        # Mencegah error jika Anda menghentikan program paksa dengan Ctrl+C
        pass 
    finally:
        # Wajib mengembalikan kursor terminal seperti semula
        show_cursor()

if __name__ == "__main__":
    main()