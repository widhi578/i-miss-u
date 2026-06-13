import os
import time
import random
import shutil

# Mengaktifkan dukungan ANSI Escape Characters untuk Windows Command Prompt
if os.name == 'nt':
    os.system('')

def hide_cursor():
    print('\033[?25l', end='')

def show_cursor():
    print('\033[?25h', end='')

def move_cursor_top_left():
    print('\033[H', end='')

def clear_screen_completely():
    print('\033[2J\033[H', end='')

def create_new_row(width):
    # Membuat satu baris bintang baru
    line = ""
    for _ in range(width):
        # Peluang 2% agar bintangnya tidak terlalu padat & lebih elegan
        if random.random() < 0.05:  
            line += random.choice(['*', '.', '+'])
        else:
            line += " "
    return line

def main():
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
        
        term_size = shutil.get_terminal_size()
        width = term_size.columns
        # Dikurangi 1 untuk mencegah terminal melakukan auto-scroll yang bikin kedip
        height = term_size.lines - 1 

        # Intro
        print("\n" * (height // 2))
        print("✦ MERRY CHRISTMAS, I MISS YOU ✦".center(width))
        time.sleep(2.5)

        # Membuat langit kosong di awal, jadi bintangnya perlahan "turun" masuk ke layar
        star_bg = [" " * width for _ in range(height)]

        for lyric, duration in lyrics:
            start_time = time.time()
            clear_screen_completely() 

            while time.time() - start_time < duration:
                term_size = shutil.get_terminal_size()
                width = term_size.columns
                height = term_size.lines - 1
                
                # Sesuaikan ukuran array jika jendela terminal dibesarkan/dikecilkan
                while len(star_bg) < height:
                    star_bg.insert(0, " " * width)
                if len(star_bg) > height:
                    star_bg = star_bg[:height]

                # LOGIKA JATUH: Hapus baris paling bawah, tambahkan baris baru dari atas
                star_bg.pop()
                star_bg.insert(0, create_new_row(width))

                # Ambil background untuk dijadikan frame saat ini
                frame_lines = star_bg.copy()
                
                # LOGIKA TEKS DI TENGAH
                middle_index = height // 2
                text_len = len(lyric)
                start_pos = (width - text_len) // 2
                
                if start_pos > 0:
                    # Menyelipkan teks ke tengah baris bintang (tanpa menghapus bintang di ujung kiri/kanan)
                    mid_line = frame_lines[middle_index]
                    frame_lines[middle_index] = mid_line[:start_pos] + lyric + mid_line[start_pos + text_len:]
                else:
                    # Jika terminalnya terlalu sempit, potong teksnya
                    frame_lines[middle_index] = lyric[:width]

                move_cursor_top_left()

                # Print seluruh frame sekaligus tanpa \n di akhir untuk mencegah scroll
                print("\n".join(frame_lines), end='', flush=True)

                # Kecepatan jatuhnya efek (0.15 detik per frame = lambat & smooth)
                # Semakin besar angkanya, semakin lambat bintang turun.
                time.sleep(0.15) 

        # Outro
        time.sleep(1)
        clear_screen_completely()
        print("\n" * (height // 2))
        print("✦".center(width))
        time.sleep(1)
        clear_screen_completely()
        
    except KeyboardInterrupt:
        pass 
    finally:
        show_cursor()

if __name__ == "__main__":
    main()