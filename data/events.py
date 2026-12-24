from datetime import date
from typing import TypedDict


class Events(TypedDict):
    id: str
    title: str
    poster_url: str
    description: str | None
    event_date: date


events: list[Events] = [
    {
        "id": "c63497e5-7e77-4efb-b26d-7073889acdd8",
        "title": "Meetup BandungPy Desember 2026",
        "poster_url": "meetup-2026-12.jpg",
        "description": """
Sampurasun, Akang & Teteh!

\u200bBandung.py Meetup kali ini bakal seru banget, kesempatan kali ini kedatangan Kang Ridwan dan Kang Firmansyah dengan topik yang menarik

\u200b🗓 Sabtu, 12 Desember 2026
🕛 Jam 13.00 WIB

link regis:
https://luma.com/cawl3vvx

\u200bHTM: min. order minum yaa :D
menu: https://drive.google.com/file/d/1083bzIH7M7BlXl2G6-IK0V8z5hUnhucq/view?usp=sharing

\u200bNgobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

\u200b🔈 Mau jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

\u200b💬 Info lebih lanjut: t.me/bandungpy

\u200bYuk merapat, jangan sampai ketinggalan!
        """,
        "event_date": date(day=12, month=12, year=2026),
    },
    {
        "id": "07f313d0-8e6b-45cb-ad3d-3c76ba46efd0",
        "title": "Meetup BandungPy Oktober 2026",
        "poster_url": "meetup-2026-10.jpg",
        "description": """
    Sampurasun, Akang & Teteh ! 

Bandung.py Meetup kali ini bakal seru banget, kesempatan kali ini kedatangan kang Anto dan Kang Ikhwan dengan topik yang menarik.

🗓 Sabtu, 24 Oktober 2026
🕛 Jam 10.00 WIB


Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

🔗 Daftar dulu di sini ya: https://luma.com/j9riv6au

🔈 Minat jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

💬 Info lebih lanjut: t.me/bandungpy

Yuk merapat, jangan sampai ketinggalan!
    """,
        "event_date": date(day=24, month=10, year=2026),
    },
    {
        "id": "1915d02e-a0bb-46d8-8724-3a81c1b74c05",
        "title": "Meetup BandungPy September 2026",
        "poster_url": "meetup-2026-09.jpg",
        "description": """
            Sampurasun, Akang & Teteh! 

Bandung.py Meetup kali ini bakal seru banget, kesempatan kali ini kedatangan kang Adi dan Kang Alwin dengan topik yang menarik

🗓 Sabtu, 19 September 2026
🕛 Jam 10.00 WIB


Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

🔗 Daftar dulu di sini ya: https://luma.com/jmgyk81k

🔈 Mau jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

💬 Info lebih lanjut: t.me/bandungpy

Yuk merapat, jangan sampai ketinggalan!
            """,
        "event_date": date(day=19, month=9, year=2026),
    },
    {
        "id": "09c694f8-458b-488e-9275-f12e6d811ad3",
        "title": "PyconID 2026",
        "poster_url": "PyconId-2026.png",
        "description": """
            🎉 It's the Day!
 
The moment everyone has been waiting for is finally here!
Python Conference Indonesia 2026 starts today! 🔥
 
Before joining the event, don't forget to review the Do's & Don'ts shared in yesterday's post. Also, make sure to check the information on how to get to the venue in yesterday's post. 🙌
 
Looking forward to seeing everyone at PyCon ID 2026 today and tomorrow! 🐍✨
 
📅 August 8–9, 2026
📍 BINUS University, Anggrek Campus
 
See you there! 👋
            """,
        "event_date": date(day=8, month=8, year=2026),
    },
    {
        "id": "8acb3a91-a2c8-41d6-b945-85e7237f325e",
        "title": "Meetup Online BandungPy Juli 2026",
        "poster_url": "meetup-2026-07.jpg",
        "description": """
            Sampurasun, Akang & Teteh! 

Bandung.py Meetup kali ini online dulu yaa, kesempatan kali ini kedatangan kang Budi dengan topik yang sedang hangat dibicarakan

🗓 Sabtu, 18 Juli 2026
🕛 Jam 13.00 WIB
📍 https://luma.com/m2g1zryo


Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

🔗 Daftar dulu di sini ya: https://luma.com/m2g1zryo

🔈 Mau jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

💬 Info lebih lanjut: t.me/bandungpy

Yuk merapat, jangan sampai ketinggalan!
            """,
        "event_date": date(day=18, month=7, year=2026),
    },
    {
        "id": "dd6d62a6-c565-4e15-bb74-7d070380a950",
        "title": "Meetup BandungPy Juni 2026",
        "poster_url": "meetup-2026-06.jpg",
        "description": """
            Sampurasun, Akang & Teteh! 

Bandung.py Meetup kali ini bakal seru banget, karena kita kedatangan Kang Aries dan Kang Ridwan


🗓 Sabtu, 20 Juni 2026
🕛 Jam 13.00 WIB
📍 Afterwell Coffee and Matcha
J Jl. Cigadung Raya Tengah No.16, Cigadung, Kec. Cibeunying Kaler, Kota Bandung
https://maps.app.goo.gl/vVXUiipVpb5Q3UQ96

Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

🔗 Daftar dulu di sini ya: bit.ly/bdgpymeetup

🔈 Mau jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

💬 Info lebih lanjut: t.me/bandungpy

Yuk merapat, jangan sampai ketinggalan!
            """,
        "event_date": date(day=10, month=6, year=2026),
    },
    {
        "id": "9a57e1c8-72b5-4f8f-9fd1-d716fb71b76b",
        "title": "Meetup BandungPy Mei 2026",
        "poster_url": "meetup-2026-05.jpg",
        "description": """
            Sampurasun, Akang & Teteh! 

Bandung.py Meetup kali ini bakal seru banget, karena kita kedatangan Teh Indah @IndahMutiahmz dan Kang Budi @asadanraga ! 


🗓 Sabtu, 23 Mei 2026
🕛 Jam 13.00 WIB
📍 Monsoon Space D'Botanica Mall
Jl. Dr. Djunjunan No.143-149, Pajajaran, Cicendo – Bandung
https://maps.app.goo.gl/5sNEUGxkPrwu6o1c9

Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

🔗 Daftar dulu di sini ya: bit.ly/bdgpymeetup

🔈 Mau jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

💬 Info lebih lanjut: t.me/bandungpy

Yuk merapat, jangan sampai ketinggalan!
            """,
        "event_date": date(day=23, month=5, year=2026),
    },
    {
        "id": "f0a01d9b-e254-4077-bc3b-4e289dc701f8",
        "title": "Meetup & Halal bi Halal BandungPy April 2026",
        "poster_url": "meetup-2026-04.jpg",
        "description": """
            Sampurasun, Akang & Teteh! 🙏

Bandung.py ngajak kalian buat ngariung di momen penuh kebersamaan lewat acara Halal Bihalal Bandung.py 

Mari kita saling memaafkan, mempererat silaturahmi, dan menikmati waktu hangat bareng komunitas Python Bandung 🐍



🎤 Line Up Speaker:
Kang Alwin @alwint3r
Kang Alvin @arf321x


🗓 Sabtu, 18 April 2026
🕛 Jam 13.00 WIB
📍 Monsoon Space D'Botanica Mall
Jl. Dr. Djunjunan No.143-149, Pajajaran, Cicendo – Bandung
https://maps.app.goo.gl/5sNEUGxkPrwu6o1c9

🔗 Daftar dulu di sini ya: 
bit.ly/bdgpymeetup
bit.ly/bdgpymeetup
bit.ly/bdgpymeetup

🔈 Mau jadi speaker juga? Cek di sini: 
bit.ly/bdgpyspeaker

💬 Info lebih lanjut: 
t.me/bandungpy
            """,
        "event_date": date(day=18, month=4, year=2026),
    },
    {
        "id": "4d44a9f6-c2c2-430a-9614-a7b03c4f57b6",
        "title": "Bukber.py dengan Qwen AI",
        "poster_url": "meetup-2026-03.jpg",
        "description": """
            Sampurasun, Akang & Teteh!

Bandung.py Meetup kembali hadir dan kali ini lebih spesial dari biasanya!
Kami berkolaborasi bersama QWEN AI, dan bertepatan dengan bulan suci Ramadan, kita sekalian adakan Buka Puasa Bersama (BukBer) 

Siap-siap untuk sore penuh insight, networking, dan silaturahmi hangat bareng komunitas Python Bandung!

🎤 Line Up Speaker:
Kang Fadhel
Mba Febria

Topik menarik, sharing pengalaman real-world, dan diskusi santai tapi berbobot!

🗓 Sabtu, 07 Maret 2026
🕓 16.30 WIB – selesai (lanjut BukBer)
📍 Rooftop Coffee Dago
Jl. Citra Green Raya No.17, Dago, Kecamatan Coblong, Kota Bandung
📌 https://maps.app.goo.gl/vwgusjmsfS2Szeqx5

🔗 Daftar sekarang:
bit.ly/bdgpymeetup

🎙 Tertarik jadi speaker di event berikutnya?
bit.ly/bdgpyspeaker

💬 Info & diskusi komunitas:
t.me/bandungpy

Mari manfaatkan Ramadan ini bukan hanya untuk meningkatkan spiritualitas, tapi juga memperluas relasi dan ilmu 

Yuk merapat, jangan sampai ketinggalan!
            """,
        "event_date": date(day=7, month=3, year=2026),
    },
    {
        "id": "67aa4aa9-0f78-4fe2-bbe2-8e0249d59eec",
        "title": "Meetup BandungPy Januari 2026",
        "poster_url": "meetup-2026-01.jpg",
        "description": """
            Sampurasun, Akang & Teteh! 

Bandung.py Meetup kali ini bakal seru banget, karena kita kedatangan Kang Dhiya dan Kang Budi! 
dan kita juga kedatangan dari teman2 Pyladies Bandung nih.

🗓 Sabtu, 10 Januari 2026
🕛 Jam 13.00 WIB
📍 Monsoon Space D'Botanica Mall
Jl. Dr. Djunjunan No.143-149, Pajajaran, Cicendo – Bandung
https://maps.app.goo.gl/5sNEUGxkPrwu6o1c9

Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

🔗 Daftar dulu di sini ya: bit.ly/bdgpymeetup

🔈 Mau jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

💬 Info lebih lanjut: t.me/bandungpy

Yuk merapat, jangan sampai ketinggalan!
            """,
        "event_date": date(day=10, month=1, year=2026),
    },
    {
        "id": "60343a03-a5d0-4d5e-9cbe-1e4a8e2741e5",
        "title": "PyconID 2025",
        "poster_url": "PyconId-2025.png",
        "description": """
        New momentum begins
Indonesia’s biggest Python conference is ready to bring together community, innovation, and collaboration on one extraordinary stage.

📍 Trilogi University, Jakarta
🗓️ December 13 – 14, 2025

🌐 Explore More at pycon.id

#PyCon #PyConID #PyConID2025 #PyConID25 #PythonID #HIMASI
        """,
        "event_date": date(day=13, month=12, year=2025),
    },
    {
        "id": "41fbb630-e4fc-4d53-bac4-8810de04e7e9",
        "title": "Meetup BandungPy November 2025",
        "poster_url": "meetup-2025-11.jpg",
        "description": """
            Sampurasun, Akang & Teteh! 

Bandung.py Meetup kali ini bakal seru banget, karena kita kedatangan Kang Arsy dan Kang Pray! 

🗓 Minggu, 16 November 2025
🕛 Jam 13.00 WIB
📍 Monsoon Space D'Botanica Mall
Jl. Dr. Djunjunan No.143-149, Pajajaran, Cicendo – Bandung
https://maps.app.goo.gl/5sNEUGxkPrwu6o1c9

Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

🔗 Daftar dulu di sini ya: bit.ly/bdgpymeetup

🔈 Mau jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

💬 Info lebih lanjut: t.me/bandungpy

Yuk merapat, jangan sampai ketinggalan!
            """,
        "event_date": date(day=16, month=11, year=2026),
    },
    {
        "id": "2c2f831f-eb8b-4833-b75e-ad7efd50447c",
        "title": "NgarumPy Meetup & PyNight 2025",
        "poster_url": "meetup-2025-10.jpg",
        "description": """
            Sampurasun...
Akang dan Teteh

Meetup Bandung.py edisi okober ini dengan Tema NgarumPy, regular meetup seperti biasanya dengan ada lanjutan acara yaitu NightPy dengan agenda:

- Sprint Web PyCon ID :
https://github.com/pyconid/pyconid25-fe
https://github.com/pyconid/pyconid25-be

- Sharing Talks

- Grill n Eat

- Chill n Fun

- Swimming

- Billiard

🗓 Kegiatan ini akan dilaksanakan pada Sabtu - Minggu, 25 - 26 Oktober 2025 pukul 14.00 WIB
di Villa North Castle , 

📍 Jl. Ligar Agung No.29, Bukit Ligar, Bandung
https://maps.app.goo.gl/Bnb5Ma3CQNbjZWie9

🔗 Daftar dulu di sini ya: https://bit.ly/bandungpynight
🔗 Daftar dulu di sini ya: https://bit.ly/bandungpynight
🔗 Daftar dulu di sini ya: https://bit.ly/bandungpynight

Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

Tertarik menjadi speaker: http://bit.ly/bdgpyspeaker
Info lebih lanjut: https://t.me/bandungpy
            """,
        "event_date": date(year=2025, month=10, day=25),
    },
    {
        "id": "4dc90438-60c0-40c0-9684-d02823aedee5",
        "title": "Meetup BandungPy September 2025",
        "poster_url": "meetup-2025-09.jpg",
        "description": """
            Sampurasun, Akang & Teteh! 

Bandung.py Meetup kali ini bakal seru banget, karena kita kedatangan Kang Ilham dan Kang Budi! 

🗓 Minggu, 21 September 2025
🕛 Jam 12.00 WIB
📍 Monsoon Space D'Botanica Mall
Jl. Dr. Djunjunan No.143-149, Pajajaran, Cicendo – Bandung
https://maps.app.goo.gl/5sNEUGxkPrwu6o1c9

Ngobrol santai, sharing ilmu, kolaborasi, plus tentu aja silaturahmi bareng komunitas Python Bandung 🐍

🔗 Daftar dulu di sini ya: bit.ly/bdgpymeetup

🔈 Mau jadi speaker juga? Cek di sini: bit.ly/bdgpyspeaker

💬 Info lebih lanjut: t.me/bandungpy

Yuk merapat, jangan sampai ketinggalan!
            """,
        "event_date": date(year=2025, month=9, day=21),
    },
]
