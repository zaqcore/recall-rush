"""GCSE Computer Science papers. Questions and mark schemes written by us, not by an exam board or the AI."""
from subjects.bank import Bank, chart, claim, code, number, scatter, size, table, words

SIZES = {10: size("10 questions", 35, 40, {k: 2 for k in range(1, 6)}), 15: size("15 questions", 50, 55, {k: 3 for k in range(1, 6)}),
         30: size("Full paper", 70, 75, {k: 4 for k in range(1, 6)})}
BANK = Bank("GCSE Computer Science", "Humanities and more", "code", {}, SIZES, "Paper", {"systems": "Computer systems", "programming": "Algorithms and programming"})
add, ask = BANK.add, BANK.ask
import math

from subjects.bank import whole

PEOPLE = ["Mia", "Amir", "Josh", "Priya", "Leah", "Omar", "Chloe", "Zara", "Tom", "Yusuf", "Aisha", "Callum", "Grace", "Dan"]


def show(n):
    """1200.0 -> 1200, 12000 -> 12,000 and 0.250 -> 0.25"""
    n = round(n, 6)
    if n == int(n):
        return f"{int(n):,}" if abs(n) >= 10000 else str(int(n))
    return f"{n:.6f}".rstrip("0")


def bits(n, size=8):
    return f"{n:0{size}b}"


def binary(question, answer, *steps):
    """An answer in binary. The exact digits matter, so it isn't marked like an ordinary number."""
    return number(question, answer, *steps, form="words", accept=[f"{answer[:-4]} {answer[-4:]}", f"0b{answer}"])


def hexa(question, n, *steps, size=2):
    answer = f"{n:0{size}X}"
    return number(question, answer, *steps, form="words", accept=[f"0x{answer}", f"#{answer}", f"{answer[:1]} {answer[1:]}"])


def places(n):
    """128 + 32 + 1, the place values that make a number."""
    return " + ".join(str(2 ** i) for i in range(7, -1, -1) if n >> i & 1)


# ================================================================ COMPUTER SYSTEMS
# ---------------------------------------------------------------- level 1

add("Hardware", "CPU", 1, words("Name the part of the CPU that carries out calculations and makes logical comparisons.", 1, ["arithmetic logic unit, or ALU"], "The arithmetic logic unit (ALU).", "control unit, or registers"), only="systems")

add("Impact", "Ethics, law and environment", 1, words("Name the UK law that makes it illegal to access a computer system without permission.", 1, ["Computer Misuse Act, with or without the year 1990"], "The Computer Misuse Act.", "Data Protection Act, or \"hacking law\""), only="systems")

add("Networks", "Networks", 1, words("Name the type of network that connects computers over a small area, such as inside one school.", 1, ["local area network, or LAN"], "A local area network (LAN).", "WAN, the internet or Wi-Fi"), only="systems")


@ask("Data", "Binary and hexadecimal", 1, "systems")
def how_many_values(r):
    n = r.choice([3, 4, 5, 6, 7, 8])
    return [number(f"How many different values can be represented with {n} bits?", 2 ** n, unit="values", check=f"2**{n}")]


add("Networks", "Network security", 1, words("Name the type of malware that locks or encrypts a user's files and demands money to get them back.", 1, ["ransomware"], "Ransomware.", "virus, or malware"), only="systems")


@ask("Data", "Binary and hexadecimal", 1, "systems")
def binary_to_denary(r):
    n = r.choice([n for n in range(35, 250) if bin(n).count("1") in (3, 4)])
    return [number(f"Convert the binary number {bits(n)} into denary (decimal).", n, f"adds the place values {places(n)}", check=places(n).replace(" ", ""))]


@ask("Data", "Memory and storage", 1, "systems")
def change_units(r):
    a, b = r.choice([3, 5, 8, 12, 20]), r.choice([2, 4, 6, 7, 9])
    return whole([number(f"How many megabytes (MB) are there in {b} gigabytes (GB)?", b * 1000, unit="MB", check=f"{b}*1000"), number(f"How many bits are there in {a} bytes?", a * 8, unit="bits", check=f"{a}*8")],
                 "In this question, each unit from kilobytes upwards is 1000 times bigger than the one before it.")


add("Hardware", "Memory and storage", 1,
    words("State what is meant by volatile memory.", 1, ["it loses its data when the power is turned off"], "It loses its contents when the power is switched off.", "it can be changed"),
    words("State what RAM is used for in a computer.", 1, ["it stores the programs, data or instructions that are being used at the moment, or that are currently running"], "It holds the programs and data that are being used at the moment.", "it stores files permanently, or \"memory\""),
    stem="RAM is a type of volatile memory.", only="systems")

add("Software", "Operating systems and software", 1, words("Give two jobs that an operating system does.", 2,
    ["manages memory, or decides what is held in RAM", "manages files and folders, or lets you save, move, copy and delete files", "provides a user interface", "manages user accounts, passwords or access rights", "manages hardware or peripherals, or uses drivers", "runs several programs at once (multitasking), or shares out processor time"],
    "It manages the memory and provides a user interface.", "it runs the computer"), only="systems")

# ---------------------------------------------------------------- level 2


@ask("Data", "Binary and hexadecimal", 2, "systems")
def denary_to_binary(r):
    n = r.choice([n for n in range(37, 250) if bin(n).count("1") in (3, 4, 5)])
    return [binary(f"Convert the denary (decimal) number {n} into binary. Give your answer as 8 bits.", bits(n), f"finds the place values that add up to {n}: {places(n)}")]


@ask("Data", "Binary and hexadecimal", 2, "systems")
def hex_to_denary(r):
    a, b = r.randint(2, 9), r.randint(10, 15)
    if r.random() < 0.4:
        a, b = b, a
    n = a * 16 + b
    return [number(f"Convert the hexadecimal number {n:02X} into denary (decimal).", n, f"{a} × 16 = {a * 16}, or changes both digits: {a} and {b}, or writes {bits(n)}", check=f"{a}*16+{b}")]


add("Hardware", "CPU", 2, words("Describe what happens in the fetch-execute cycle.", 3,
    ["an instruction is fetched from main memory (RAM) into the CPU", "the instruction is decoded, or the control unit works out what it means", "the instruction is executed, or carried out", "the cycle then repeats for the next instruction"],
    "The next instruction is fetched from main memory. It is decoded by the control unit to work out what to do. Then it is executed.", "fetch, decode, execute, with no detail about instructions"), only="systems")


@ask("Data", "Images, sound and compression", 2, "systems")
def image_bytes(r):
    w, h, d = r.choice([(20, 10, 4), (32, 32, 2), (16, 10, 4), (40, 25, 4), (100, 50, 2), (64, 32, 1), (50, 40, 3)])
    return [number(f"An image is {w} pixels wide and {h} pixels high. It uses {d} bit{'s' if d > 1 else ''} for each pixel. Calculate the size of the image data in bytes.", w * h * d // 8, f"{w} × {h} = {w * h} pixels", f"{w * h} × {d} ÷ 8, or divides your own number of bits by 8", unit="bytes", check=f"{w}*{h}*{d}/8")]


add("Networks", "Network security", 2, words("Describe what a firewall does.", 2,
    ["it monitors or checks the traffic (data) coming into and going out of a network or computer", "it compares the traffic with a set of rules", "it blocks traffic that is not allowed, or lets only allowed traffic through"],
    "A firewall checks the data entering and leaving a network, and blocks anything that breaks its rules.", "it removes viruses, or it keeps you safe"), only="systems")

add("Hardware", "Memory and storage", 2, words("Give three reasons why a solid state drive is a better choice than a magnetic hard disk drive for a laptop.", 3,
    ["it reads and writes data faster, or programs load faster", "it has no moving parts, so it is less likely to be damaged if the laptop is dropped or moved", "it uses less power, so the battery lasts longer", "it is lighter or smaller", "it makes no noise"],
    "It is faster, it has no moving parts so it isn't damaged as easily if it's dropped, and it uses less power so the battery lasts longer.", "it is cheaper, or it holds more"), only="systems")

add("Networks", "Networks", 2, claim("Omar says, \"The internet and the World Wide Web are the same thing.\" Is Omar correct?", False,
    ["the internet is the global network of connected networks, or the hardware and connections", "the World Wide Web is the collection of websites or web pages that you reach using the internet, or a service that runs on it"],
    "No, because the internet is a worldwide network of connected networks. The World Wide Web is the collection of web pages that you reach using the internet.", "one is bigger than the other"), only="systems")

add("Data", "Images, sound and compression", 2, words("Explain why a program file should be compressed with lossless compression, and not lossy compression.", 2,
    ["lossy compression permanently removes some of the data", "the program would not work properly if any of its code were missing or changed", "lossless compression lets the original file be rebuilt exactly"],
    "Lossy compression removes some data for good, and a program wouldn't work if some of its code were missing.", "lossless is better quality"), only="systems")

add("Impact", "Ethics, law and environment", 2, words("Describe three ways that people can reduce the harm that their phones and computers do to the environment.", 3,
    ["keep devices for longer, or repair or upgrade them instead of buying new ones", "recycle old devices at a proper recycling point, so materials can be used again or don't go to landfill", "sell or give away devices that still work", "turn devices off, or use sleep or power-saving settings, to use less electricity", "charge or run them with electricity from renewable sources"],
    "Keep a phone for longer instead of buying a new one. Recycle old devices so that the metals can be used again. Turn computers off when they aren't being used to save electricity.", "stop using technology, or \"be green\""), only="systems")

# ---------------------------------------------------------------- level 3


@ask("Data", "Binary and hexadecimal", 3, "systems")
def add_binary(r):
    a, b = r.choice([(54, 39), (77, 46), (91, 58), (115, 71), (43, 105), (86, 61), (103, 92), (29, 118)])
    return [binary(f"Add these two binary numbers. Give your answer as 8 bits.\n\n{bits(a)} + {bits(b)}", bits(a + b), "carries a 1 correctly at least once, or changes both numbers into denary correctly", f"the last four digits are {bits(a + b)[4:]}, or a denary total of {a + b}")]


@ask("Data", "Binary and hexadecimal", 3, "systems")
def hex_and_binary(r):
    a = r.randint(2, 9) * 16 + r.randint(10, 15)
    b = r.randint(10, 15) * 16 + r.randint(1, 9)
    return [hexa(f"Convert the binary number {bits(a)} into hexadecimal.", a, f"splits it into {bits(a)[:4]} and {bits(a)[4:]}, or finds {a} in denary, or gets one of the two digits right"),
            binary(f"Convert the hexadecimal number {b:02X} into binary. Give your answer as 8 bits.", bits(b), f"finds {b >> 4} and {b & 15}, or {b} in denary, or gets one group of four bits right")]


add("Hardware", "CPU", 3, words("Explain why processor B is likely to run most programs faster than processor A.", 4,
    ["B has a higher clock speed (3.5 GHz, not 2.5 GHz)", "a higher clock speed means more instructions are carried out each second", "B has more cores (4, not 2)", "more cores mean more instructions can be carried out at the same time", "B has more cache (8 MB, not 4 MB)", "cache is faster to reach than RAM, so with more cache the CPU spends less time waiting for data or instructions"],
    "B has a higher clock speed, so it carries out more instructions each second. It also has 4 cores instead of 2, so it can carry out more instructions at the same time.", "numbers without saying which processor is better, or \"it is newer\""),
    stem="The table compares two processors.", picture=table(["", "Processor A", "Processor B"], ["Clock speed (GHz)", "2.5", "3.5"], ["Cores", 2, 4], ["Cache (MB)", 4, 8]), only="systems")


@ask("Data", "Images, sound and compression", 3, "systems")
def sound_size(r):
    rate, secs, depth = r.choice([(8000, 30, 8), (44100, 10, 16), (16000, 20, 16), (22000, 12, 16), (10000, 60, 8), (48000, 5, 16), (20000, 15, 24)])
    total = rate * secs * depth
    return [number(f"A sound is recorded for {secs} seconds with one channel. The sample rate is {show(rate)} Hz (samples each second) and the bit depth is {depth} bits. Calculate the file size in kilobytes (kB). Use 1 kB = 1000 bytes.", show(total / 8000), f"{show(rate)} × {secs} = {show(rate * secs)} samples, or multiplies any two of the three numbers",
                   f"{show(rate * secs)} × {depth} = {show(total)} bits", "divides by 8, or divides by 1000", unit="kB", check=f"{rate}*{secs}*{depth}/8/1000")]


add("Networks", "Networks", 3,
    words("Name the protocol used to send an email from one mail server to another.", 1, ["SMTP, or Simple Mail Transfer Protocol"], "SMTP.", "IMAP or POP, which are for collecting email"),
    words("Name the protocol used to load a web page over an encrypted connection.", 1, ["HTTPS, or Hypertext Transfer Protocol Secure"], "HTTPS.", "HTTP"),
    words("Name the protocol designed for moving files from one computer to another over a network.", 1, ["FTP, or File Transfer Protocol, or SFTP"], "FTP."),
    stem="Computers on a network follow protocols.", only="systems")

add("Networks", "Network security", 3, claim("Tom uses the password football1 for his email. He says, \"It is strong, because it has 9 characters.\" Is Tom correct?", False,
    ["it contains a common word, or a dictionary word, so it is easy to guess", "it has no capital letters or symbols, or uses only a few types of character", "software that tries lots of passwords (a brute-force or dictionary attack) would find it quickly, or a longer password would take longer to find"],
    "No, because football is a common word that is easy to guess. It has no capital letters or symbols. A brute-force attack that tries lots of passwords would find it quickly.", "it is a bad password"), only="systems")

add("Software", "Operating systems and software", 3, words("A laptop is stolen. All the files on it were protected with encryption software. Explain how this protects the files.", 3,
    ["encryption scrambles the data, or turns it into a form that can't be understood (ciphertext)", "a key or password is needed to decrypt it", "the thief does not have the key, or could not easily guess it", "it still works if the storage drive is taken out and put in another computer"],
    "Encryption scrambles the data so that it can't be understood. A key is needed to decrypt it. The thief doesn't have the key, so the files are useless to them.", "it stops the thief from stealing or deleting the files"), only="systems")

add("Impact", "Ethics, law and environment", 3,
    words("Describe two arguments for doing this.", 2,
          ["it could reduce theft, or save the shop money", "staff could be warned quickly, or it is faster than people checking the cameras", "staff or customers may feel safer"],
          "It could reduce theft, and staff would be warned quickly when a known thief comes in.", "it is good, with no reason"),
    words("Describe two arguments against doing this.", 2,
          ["it invades the privacy of customers, or they may not have agreed to it", "it can make mistakes, so an innocent person could be accused", "it may be less accurate for some groups of people, which is unfair", "face data is personal, so it must be stored securely and lawfully, or could be stolen by hackers"],
          "It invades the privacy of customers who have done nothing wrong. It can also make mistakes, so an innocent person could be accused.", "it is bad, with no reason"),
    stem="A shop wants to use cameras with facial recognition to spot people who have stolen from it before.", only="systems")


@ask("Data", "Binary and hexadecimal", 3, "systems")
def shift_left(r):
    n, by = r.choice([(13, 2), (21, 3), (25, 2), (11, 3), (46, 2), (19, 3), (27, 2)])
    return whole([binary(f"Carry out a left shift of {by} places on this number. Give your answer as 8 bits.", bits(n << by)),
                  number("Write your answer to the shift in denary (decimal).", n << by, check=f"{n}*2**{by}"),
                  words(f"State the effect that a left shift of {by} places has on the value of the number.", 1, [f"it multiplies it by {2 ** by}"], f"It multiplies the number by {2 ** by}.", f"it makes it bigger, or multiplies it by {by}")],
                 f"Here is an 8-bit binary number: {bits(n)}")


# ---------------------------------------------------------------- level 4

add("Networks", "Networks", 4, words("Compare using wired (Ethernet) connections with using Wi-Fi in an office.", 4,
    ["wired connections are usually faster, or can carry more data each second, than Wi-Fi", "wired connections are more reliable, or Wi-Fi can suffer from interference, walls or distance", "wired is more secure, because Wi-Fi signals can be picked up by people nearby", "Wi-Fi lets people move around, but wired devices must stay near a socket", "it is easier or cheaper to add new devices with Wi-Fi, because wired connections need cables", "cables can be a trip hazard or look untidy, but Wi-Fi does not need them for each device"],
    "Wired connections are usually faster than Wi-Fi. They are also more reliable, because Wi-Fi can be affected by walls and interference. Wi-Fi lets people move around with laptops, but wired devices must stay near a socket. Wi-Fi signals can be picked up by people nearby, so wired is more secure.", "one is better, with no reason"), only="systems")

add("Networks", "Network security", 4, words("A school wants to protect its network from attacks. Explain how the school could do this.", 5,
    ["use a firewall to check traffic and block anything that isn't allowed", "install anti-malware software and keep it updated, to find and remove malware", "make users have strong passwords, or change them if they are leaked, so that they are hard to guess", "use access levels, so users can only open or change what they need", "train staff and students to spot phishing, or not to open unknown links or attachments", "encrypt data, so it can't be understood if it is stolen", "install updates (patches) to fix weaknesses in software", "use penetration testing to find weaknesses before an attacker does", "use two-factor authentication or biometrics, so a stolen password isn't enough to log in"],
    "The school could use a firewall to check traffic and block anything not allowed. It should install anti-malware software to find and remove malware. Users should have strong passwords that are hard to guess. Access levels would stop students from opening staff files. Staff should be trained to spot phishing emails.", "\"better security\", or a method with no reason"), only="systems")


@ask("Data", "Images, sound and compression", 4, "systems")
def image_from_colours(r):
    w, h, d = r.choice([(400, 200, 4), (500, 400, 3), (800, 500, 5), (300, 200, 4), (640, 500, 6), (1000, 600, 8), (200, 100, 2)])
    total = w * h * d
    return [number(f"An image is {w} pixels wide and {h} pixels high. It uses {2 ** d} different colours, with the smallest number of bits possible for each pixel. Calculate the size of the image data in kilobytes (kB). Use 1 kB = 1000 bytes.", show(total / 8000), f"{d} bits for each pixel, because 2 to the power {d} is {2 ** d}",
                   f"{w} × {h} = {show(w * h)} pixels", f"{show(w * h)} × {d} ÷ 8 = {show(total / 8)} bytes, or your own number of bits ÷ 8", unit="kB", check=f"{w}*{h}*{d}/8/1000")]


add("Hardware", "Memory and storage", 4,
    words("Compare RAM and ROM.", 2,
          ["RAM is volatile but ROM is non-volatile, or ROM keeps its contents without power but RAM does not", "RAM can be written to (changed) while in use, but ROM normally can only be read"],
          "RAM is volatile, so it loses its contents without power, but ROM is non-volatile. RAM can be changed while the machine is running, but ROM is normally read-only.", "RAM is short-term and ROM is long-term"),
    words("State what the ROM would store in the washing machine.", 1, ["the program (instructions) that controls the machine, or its start-up instructions"], "The program that controls the machine.", "data, with no detail"),
    words("Give one example of what the RAM would store in the washing machine.", 1, ["data that changes, or is in use now, such as the chosen wash, the time left or the water temperature"], "The time left in the wash.", "data, with no detail"),
    stem="A washing machine is controlled by an embedded system that has both RAM and ROM.", only="systems")

add("Data", "Images, sound and compression", 4,
    words("Explain why the website should use lossy compression for the photos.", 4,
          ["lossy compression makes the files smaller", "smaller files take up less storage space on the server", "smaller files upload or download faster, or the pages load faster", "smaller files use less of a visitor's data allowance or bandwidth", "it removes detail that people are unlikely to notice", "lossless compression would not usually make photo files as small"],
          "Lossy compression makes the files smaller, so they take up less storage on the server. The pages load faster and use less of a visitor's data. It works by removing detail that people are unlikely to notice.", "it makes the photos smaller to look at"),
    words("State one drawback of using lossy compression for the photos.", 1, ["some data is lost permanently, or the original can't be got back exactly, or the quality of the photo gets worse"], "The original photo can't be got back exactly."),
    stem="A website shows thousands of large photos taken by its users.", only="systems")


@ask("Hardware", "Memory and storage", 4, "systems")
def files_on_drive(r):
    who = r.choice(PEOPLE)
    size, count, video, videos, drive = r.choice([(4, 500, 1.5, 6, 16), (5, 800, 2, 5, 32), (3, 1000, 2.5, 4, 16), (8, 250, 3, 7, 32), (6, 500, 1.5, 8, 64), (2.5, 400, 0.5, 10, 8)])
    used = size * count / 1000 + video * videos
    left = drive - used
    return whole([number("Calculate the total size of the photos in gigabytes (GB).", show(size * count / 1000), f"{show(size)} × {count} = {show(size * count)} MB", unit="GB", check=f"{size}*{count}/1000"),
                  number(f"{who} copies all the photos and videos onto an empty {drive} GB memory stick. Calculate how much space is left in GB.", show(left), f"videos: {show(video)} × {videos} = {show(video * videos)} GB", f"adds the photos and videos together, or takes them away from {drive}", unit="GB", check=f"{drive}-{size}*{count}/1000-{video}*{videos}")],
                 f"The table shows the files on {who}'s camera. Use 1 GB = 1000 MB.", table(["Type of file", "Number of files", "Size of each file"], ["Photo", count, f"{show(size)} MB"], ["Video", videos, f"{show(video)} GB"]))


add("Impact", "Ethics, law and environment", 4, words("An online shop stores the names, addresses and phone numbers of its customers. Describe four things it must do to follow data protection law.", 4,
    ["keep the data secure, for example with encryption or passwords", "use the data only for the purpose it was collected for, or tell customers how it will be used", "collect only the data that it needs", "keep the data accurate and up to date", "delete the data when it is no longer needed", "have a lawful reason to use the data, such as the customer's consent", "let customers see the data held about them, or ask for it to be corrected or deleted"],
    "The shop must keep the data secure. It must only use it for the purpose it was collected for. It must keep it accurate and up to date. It must delete it when it is no longer needed.", "not hack anyone, or not copy music"), only="systems")


@ask("Data", "Binary and hexadecimal", 4, "systems")
def overflow(r):
    a, b = r.choice([(172, 99), (200, 88), (149, 122), (225, 53), (138, 154), (197, 76), (164, 112)])
    who = r.choice(PEOPLE)
    return whole([number(f"Convert {bits(a)} into denary (decimal).", a, check=places(a).replace(" ", "")), number(f"Convert {bits(b)} into denary (decimal).", b, check=places(b).replace(" ", "")),
                  claim(f"The two numbers are added together. {who} says, \"The answer can be stored in 8 bits.\" Is {who} correct?", False, [f"the total is {a + b}, or the correct total of your own two numbers", "the largest number that 8 bits can store is 255", "there would be an overflow, or a 9th bit would be needed"],
                        f"No, because {a} + {b} = {a + b}, and the largest number 8 bits can store is 255. It would need a 9th bit, so there would be an overflow.", "it is too big, with no number given")],
                 f"Here are two 8-bit binary numbers: {bits(a)} and {bits(b)}")


add("Networks", "Networks", 4,
    words("Describe two advantages of this.", 2,
          ["if one cable or device fails, the others still work", "it is easy to add new devices without disturbing the rest", "it is easy to find which cable or device has a fault", "the switch sends data only to the device it is meant for, so there are few collisions or it stays fast"],
          "If one cable fails, the other devices still work. It is easy to add new devices.", "it is shaped like a star, or it is better"),
    words("Describe two disadvantages of this.", 2,
          ["if the central switch fails, the whole network stops working", "it needs a lot of cable, because each device has its own", "extra hardware (the switch) has to be bought, or the number of devices is limited by the sockets on the switch"],
          "If the central switch fails then the whole network stops working. It also needs a lot of cable, because every device has its own.", "it is slow, or it breaks"),
    stem="A company sets up its office network as a star, with every device connected to a central switch.", only="systems")

# ---------------------------------------------------------------- level 5

add("Hardware", "Memory and storage", 5, words("A dentist stores patient records on a computer in the building. The dentist is thinking about moving the records to cloud storage. Discuss the benefits and risks, and make a recommendation.", 6,
    ["the records could be reached from any place with an internet connection, or shared between branches", "the records would be safe if there were a fire, flood or theft in the building, or the cloud company makes backups", "there is less hardware for the dentist to buy, repair or replace", "it is easy to get more storage when it is needed", "without an internet connection, staff couldn't see the records", "health records are private, so a hacker could cause serious harm if the account or the cloud company were attacked", "there is a regular fee to pay", "the dentist has less control, or depends on the cloud company to keep the data safe and follow data protection law", "makes a clear recommendation with a reason, such as using the cloud with strong passwords and encryption"],
    "With the cloud, the records could be reached from any place with internet. They would be safe if there were a fire in the building, and the dentist would have less hardware to buy. However, if the internet failed, staff couldn't see the records. Health records are private, so an attack on the cloud company could be serious. There is also a monthly fee. I recommend the cloud, as long as the records are encrypted, because losing them in a fire would be worse.", "the cloud is easier or better, with no reason"), only="systems")


@ask("Data", "Images, sound and compression", 5, "systems")
def run_lengths(r):
    runs = r.choice([(20, 12, 8), (15, 5, 10, 10), (25, 15, 10), (18, 22, 10), (30, 6, 14), (9, 11, 20, 10), (16, 14, 20)])
    names = ["W", "B", "W", "B"]
    total, new = sum(runs), 2 * len(runs)
    row = ", ".join(f"{n} {'white' if c == 'W' else 'black'}" for n, c in zip(runs, names))
    return whole([number("How many bytes does the row use before it is compressed?", total, unit="bytes", check="+".join(map(str, runs))),
                  number("How many bytes does the row use after it is compressed?", new, f"counts {len(runs)} runs", unit="bytes", check=f"{len(runs)}*2"),
                  number("By what percentage does compression reduce the size of the row?", show((total - new) / total * 100), f"({total} − {new}) ÷ {total}, or your own number of bytes saved ÷ {total}", unit="%", check=f"({total}-{new})/{total}*100")],
                 f"One row of an image has these pixels, in order: {row}. Each pixel uses 1 byte.\n\nThe row is compressed with run-length encoding. Each run of pixels that are the same colour is stored as 1 byte for how many there are and 1 byte for the colour.")


add("Impact", "Ethics, law and environment", 5, words("Driverless cars use computers instead of a human driver. Discuss the benefits and problems this could bring for society. Include ethical and legal issues.", 6,
    ["there could be fewer accidents, because computers don't get tired, drunk or distracted", "people who can't drive, such as some disabled or older people, could travel more easily", "traffic could flow better, which could cut fuel use or pollution", "people who drive for a living, such as taxi or lorry drivers, could lose their jobs", "it is not clear who is responsible for a crash: the owner, the car maker or the programmer", "the software may have to make a choice about who is put at risk in a crash, and people disagree about what is right", "the car could be hacked, which could put lives in danger", "a fault in the software or sensors could cause an accident", "the car collects data about journeys, which affects people's privacy", "only richer people may be able to afford one at first, or it could widen the digital divide"],
    "Driverless cars could cause fewer accidents, because computers don't get tired or distracted. People who can't drive could travel more easily. However, taxi and lorry drivers could lose their jobs. There is a legal problem, because it isn't clear if the owner or the car maker is responsible for a crash. There is an ethical problem if the software has to choose who is put at risk. The car could also be hacked, which could put lives in danger.", "they are cool, or they are dangerous, with no reason"), only="systems")

add("Hardware", "CPU", 5, words("Explain how a computer runs a program that is stored in main memory. Include what each of these does: the control unit, the ALU, registers and the clock.", 6,
    ["both the program's instructions and its data are held in main memory (RAM) while it runs", "each instruction is fetched from memory into the CPU", "the instruction is then decoded and executed, and the cycle repeats", "the control unit decodes instructions, or sends signals to control the other parts of the computer", "the ALU does calculations and logical comparisons", "registers are very small, very fast stores inside the CPU that hold the data, instruction or address being used now", "the clock sends out regular pulses that keep the parts in time, or sets how many cycles happen each second", "buses carry data, addresses and control signals between the CPU and memory"],
    "The instructions and data are held in RAM. The CPU fetches each instruction from memory. It is then decoded and executed, and the cycle repeats. The control unit decodes instructions and sends signals to other parts. The ALU does calculations and comparisons. Registers are tiny, fast stores inside the CPU for the data being used now. The clock sends out pulses that keep everything in time.", "the CPU is the brain of the computer"), only="systems")


@ask("Data", "Images, sound and compression", 5, "systems")
def recording_choice(r):
    rate, mins, depth = r.choice([(40000, 2, 16), (20000, 5, 16), (50000, 3, 16), (40000, 5, 24), (10000, 10, 8), (32000, 5, 16)])
    size = rate * mins * 60 * depth / 8 / 10 ** 6
    return whole([number("Calculate the file size in megabytes (MB). Use 1 MB = 1,000,000 bytes.", show(size), f"{mins} minutes = {mins * 60} seconds", f"{show(rate)} × {mins * 60} × {depth} ÷ 8 = {show(size * 10 ** 6)} bytes, or sample rate × your own time × bit depth ÷ 8", unit="MB", check=f"{rate}*{mins}*60*{depth}/8/1000000"),
                  words("The sample rate is changed to half of what it was. State what happens to the file size.", 1, ["it halves, or it is half as big"], "The file size halves.", "it gets smaller, with no mention of how much"),
                  words("State how using half the sample rate affects the sound.", 1, ["the quality is worse, or it is less accurate, or not as close to the original, or some detail (or high sounds) is lost"], "The sound will be less like the original.", "the sound gets quieter, slower or shorter")],
                 f"A band records a song that lasts {mins} minutes with one channel. The sample rate is {show(rate)} Hz (samples each second) and the bit depth is {depth} bits.")


add("Networks", "Networks", 5, words("The TCP/IP model splits the job of sending data into four layers: application, transport, internet and link. Explain what each layer does, and why using layers is helpful.", 5,
    ["the application layer is where programs such as browsers and email use the network, or uses protocols such as HTTP, FTP and SMTP", "the transport layer sets up the connection between the two computers, or splits data into packets and checks they all arrive, or uses TCP or UDP", "the internet layer adds IP addresses, or routes packets across networks", "the link layer sends the data over the physical connection, such as Ethernet or Wi-Fi, or deals with the network hardware", "each layer does its own job, so one layer can be changed without changing the others", "layers mean that hardware and software made by different companies can work together", "each layer can be designed or tested on its own, so it is easier to develop or fix"],
    "The application layer is where programs like web browsers use protocols such as HTTP. The transport layer splits data into packets and checks they arrive. The internet layer adds IP addresses and routes the packets. The link layer sends the data over the physical connection, such as Ethernet. Layers are helpful because one can be changed without changing the others.", "naming the layers only"), only="systems")

add("Hardware", "Memory and storage", 5, words("Leah films weddings. She needs to edit very large videos on her laptop while travelling, and keep a copy of every finished film for many years. Recommend a type of storage for each job, using the table and your own knowledge.", 6,
    ["recommends solid state storage for editing", "solid state is the fastest, which matters for opening or saving very large videos", "solid state has no moving parts, so it is less likely to be damaged while travelling", "solid state is small or light, or uses less power, so it suits a laptop", "recommends magnetic hard disks (or cloud storage) for keeping the finished films", "magnetic storage costs least for each terabyte, which matters when storing many large files", "magnetic storage has a large capacity, so one drive can hold many films", "optical discs hold too little for lots of large videos, or are slow, or can be scratched", "says that a second copy should be kept somewhere else, in case a drive fails or is lost"],
    "Leah should edit on a solid state drive, because it is the fastest and her video files are very large. It has no moving parts, so it is less likely to break when she travels. For keeping finished films she should use a magnetic hard disk, because it costs the least per terabyte and has a large capacity. She should also keep a second copy somewhere else in case the drive fails.", "copying the table without using it"),
    stem="The table shows typical figures for three types of storage.", picture=table(["Type", "Typical speed (MB each second)", "Typical size", "Cost for each TB"], ["Solid state drive", 500, "1 TB", "£60"], ["Magnetic hard disk", 150, "8 TB", "£20"], ["Blu-ray disc", 30, "25 GB", "£40"]), only="systems")


@ask("Data", "Binary and hexadecimal", 5, "systems")
def colour_codes(r):
    n = r.randint(10, 15) * 16 + r.randint(1, 15)
    w, h = r.choice([(200, 100), (400, 300), (500, 200), (1000, 800), (600, 400)])
    return whole([hexa(f"The amount of red in one colour is {n} in denary. Convert {n} into hexadecimal.", n, f"{n} ÷ 16 = {n // 16} remainder {n % 16}, or writes {bits(n)}"),
                  number(f"An image is {w} pixels wide and {h} pixels high, and stores one of these colours for every pixel. Calculate the size of the image data in kilobytes (kB). Use 1 kB = 1000 bytes.", show(w * h * 3 / 1000), "24 bits, or 3 bytes, for each pixel", f"{w} × {h} × 3, or {w} × {h} × 24 ÷ 8, or number of pixels × your own bytes for each pixel", unit="kB", check=f"{w}*{h}*3/1000"),
                  words("Give one reason why programmers write colours in hexadecimal and not in binary.", 1, ["it is shorter, or uses fewer digits", "it is easier to read, remember or type correctly, or there is less chance of a mistake"], "It is shorter, so it is easier to type without a mistake.", "it takes up less memory in the computer")],
                 "Colours on a web page are made by mixing red, green and blue. The amount of each one is stored as an 8-bit number and written as two hexadecimal digits.")


add("Software", "Operating systems and software", 5, words("Priya listens to music while she edits a photo, then she saves the photo and prints it. Explain how the operating system makes this possible.", 5,
    ["it lets several programs run at once (multitasking)", "it shares the processor's time between the programs, or switches between them very quickly", "it gives each program its own space in memory, or moves programs and data in and out of RAM", "it provides a user interface, so Priya can control the programs", "it manages files, for example by letting her name the photo and choose a folder for it", "it uses a device driver to communicate with the printer or speakers", "it uses a buffer or queue, so she can carry on working while the printer prints"],
    "The operating system lets the music player and photo editor run at once by switching the processor between them very quickly. It gives each program its own space in memory. It provides a user interface so Priya can control them. When she saves the photo, it manages the file and folder. It uses a device driver to communicate with the printer.", "it runs the computer, or the apps do it"), only="systems")


# ================================================================ ALGORITHMS AND PROGRAMMING

INDEX = "The first item in an array has index 0."


def swaps(items):
    """A bubble sort: what the list looks like after each pass."""
    items, passes = list(items), []
    while True:
        moved = False
        for i in range(len(items) - 1):
            if items[i] > items[i + 1]:
                items[i], items[i + 1], moved = items[i + 1], items[i], True
        if not moved:
            return passes
        passes.append(list(items))


def listed(items):
    return ", ".join(map(str, items))


# ---------------------------------------------------------------- level 1

add("Programming", "Variables and data types", 1, words("State the most suitable data type for a variable that can only be True or False.", 1, ["Boolean, or bool"], "Boolean.", "string, or binary"), only="programming")


@ask("Programming", "Tracing code", 1, "programming")
def follow_lines(r):
    a, b, c = r.randint(3, 12), r.randint(2, 9), r.choice([2, 3])
    return whole([number("What does the program output?", (a + b) * c, check=f"({a}+{b})*{c}")],
                 "Here is a program. The sign * means multiply.\n\n" + code(f"""
x = {a}
x = x + {b}
x = x * {c}
OUTPUT x
"""))


add("Algorithms", "Searching and sorting", 1, words("Name the sorting algorithm that goes through a list again and again, comparing pairs of items that are next to each other and swapping them if they are in the wrong order.", 1,
    ["bubble sort"], "Bubble sort.", "merge sort or insertion sort"), only="programming")


@ask("Logic", "Logic", 1, "programming")
def one_gate(r):
    a, b = r.choice([0, 1]), r.choice([0, 1])
    said, value, how = r.choice([("A AND (NOT B)", a * (1 - b), f"{a}*(1-{b})"), ("(NOT A) OR B", max(1 - a, b), f"max(1-{a},{b})"), ("NOT (A AND B)", 1 - a * b, f"1-{a}*{b}"), ("NOT (A OR B)", 1 - max(a, b), f"1-max({a},{b})")])
    return [number(f"P = {said}\n\nWhat is the value of P when A = {a} and B = {b}? Answer 0 or 1.", value, check=how)]


add("Programming", "Errors and testing", 1, words("Name the type of error made when code breaks the rules of the programming language, such as a missing bracket.", 1, ["syntax error, or syntax"], "A syntax error.", "logic error, or typing error"), only="programming")

add("Programming", "Variables and data types", 1,
    words("State what a variable is.", 1, ["a named place in memory that stores a value that can change while the program runs"], "A named place in memory for a value that can change while the program is running.", "a letter such as x, or only \"a value\""),
    words("State how a constant is different from a variable.", 1, ["the value of a constant does not change while the program runs"], "A constant's value stays the same while the program runs.", "it is always a number"), only="programming")

add("Languages", "Languages and translators", 1, words("Give two advantages of writing a program in a high-level language instead of a low-level language.", 2,
    ["it is easier to read, write or understand, or it is closer to English", "it is easier or quicker to find and fix errors", "the same code can be used on different types of computer (it is portable)", "one line can do the work of many machine code instructions, so programs are quicker to write", "it has built-in structures or libraries that save the programmer time"],
    "It is easier to read because it is closer to English, and the same code can be used on different types of computer.", "it runs faster, or it is better"), only="programming")


@ask("Programming", "Arrays and subroutines", 1, "programming")
def array_items(r):
    fruit = r.sample(["apple", "banana", "cherry", "grape", "lemon", "mango", "peach", "plum"], 5)
    i, j = r.sample(range(1, 5), 2)
    items = ", ".join(f'"{f}"' for f in fruit)
    return whole([number(f"What is stored in fruit[{i}]?", fruit[i], form="words", accept=[f'"{fruit[i]}"', f"'{fruit[i]}'"]), number(f"What is the index of \"{fruit[j]}\"?", j, check=j)],
                 f"{INDEX}\n\n" + code(f"fruit = [{items}]"))


@ask("Programming", "Variables and data types", 1, "programming")
def div_and_mod(r):
    b = r.choice([4, 5, 6, 7, 8, 9])
    q, m = r.randint(2, 6), r.randint(1, b - 1)
    a = b * q + m
    return whole([number(f"What is the value of {a} DIV {b}?", q, check=f"({a}-{m})/{b}"), number(f"What is the value of {a} MOD {b}?", m, check=f"{a}-{b}*{q}")],
                 "DIV gives the whole number part of a division. MOD gives the remainder.")


# ---------------------------------------------------------------- level 2


@ask("Programming", "Tracing code", 2, "programming")
def for_total(r):
    start, n, k = r.choice([0, 5, 10]), 4, r.choice([2, 3, 4, 5])
    line, each = r.choice([(f"total = total + i * {k}", lambda i: i * k), (f"total = total + i + {k}", lambda i: i + k)])
    t, seen = start, []
    for i in range(1, n + 1):
        t += each(i)
        seen.append(t)
    plus = "+".join(str(each(i)) for i in range(1, n + 1))
    return whole([number("What does the program output?", t, f"total is {seen[0]} after the first time round the loop", f"total is {seen[1]} and then {seen[2]} after the second and third times", check=f"{start}+{plus}")],
                 f"This loop runs with i = 1, 2, 3 and then {n}.{' The sign * means multiply.' if '*' in line else ''}\n\n" + code(f"""
total = {start}
FOR i = 1 TO {n}
    {line}
NEXT i
OUTPUT total
"""))


@ask("Algorithms", "Searching and sorting", 2, "programming")
def linear_count(r):
    items = r.sample(range(10, 60), 7)
    while items == sorted(items):
        r.shuffle(items)
    at = r.randint(3, 6)
    return whole([number(f"A linear search looks for {items[at]} in this list. How many items does it check, including {items[at]}?", at + 1, unit="items", check=at + 1),
                  words("State why a binary search can't be used on this list as it is.", 1, ["the list is not in order, or a binary search needs a sorted list"], "The list isn't in order.", "it is too short, or it has numbers in it")],
                 "Here is a list: " + listed(items))


add("Programming", "Errors and testing", 2,
    words("A user must type a month as a number from 1 to 12. Name the validation check that makes sure the number is not too small or too big.", 1, ["range check"], "A range check.", "length check, or just \"validation\""),
    words("A user leaves the box for their name empty. Name the validation check that spots this.", 1, ["presence check"], "A presence check.", "length check, or empty check"), only="programming")


@ask("Logic", "Logic", 2, "programming")
def truth_rows(r):
    said, f, how = r.choice([("NOT (A AND B)", lambda a, b: 1 - a * b, "1-{a}*{b}"), ("NOT (A OR B)", lambda a, b: 1 - max(a, b), "1-max({a},{b})"), ("A AND (NOT B)", lambda a, b: a * (1 - b), "{a}*(1-{b})"), ("(NOT A) AND B", lambda a, b: (1 - a) * b, "(1-{a})*{b}"), ("A OR (NOT B)", lambda a, b: max(a, 1 - b), "max({a},1-{b})"), ("(NOT A) OR B", lambda a, b: max(1 - a, b), "max(1-{a},{b})")])
    names, rows = ["first", "second", "third"], r.sample([(0, 0), (0, 1), (1, 0), (1, 1)], 3)
    return whole([number(f"What is Q in the {names[i]} row of the table?", f(a, b), check=how.format(a=a, b=b)) for i, (a, b) in enumerate(rows)],
                 f"The table is part of a truth table for Q = {said}. Every answer is 0 or 1.", table(["A", "B", "Q"], *[[a, b, "?"] for a, b in rows]))


add("Languages", "Languages and translators", 2, claim("Grace says, \"An interpreter translates the whole program into machine code before any of it runs.\" Is Grace correct?", False,
    ["an interpreter translates and runs the program one line (or instruction) at a time", "it is a compiler that translates the whole program before it runs"],
    "No, because an interpreter translates and runs one line at a time. A compiler is what translates the whole program before it runs.", "an interpreter is slower"), only="programming")

add("Algorithms", "Algorithms", 2,
    words("State what is meant by decomposition.", 1, ["breaking a problem down into smaller parts that are easier to solve"], "Breaking a problem into smaller parts that are easier to solve."),
    words("State what is meant by abstraction.", 1, ["removing or ignoring details that aren't needed, or focusing only on the important parts of a problem"], "Leaving out details that aren't needed, to focus on what matters.", "making it simpler, with no mention of detail"), only="programming")


@ask("Programming", "Selection and iteration", 2, "programming")
def ticket_price(r):
    low, high = r.choice([(5, 16), (4, 18), (3, 12), (6, 15)])
    full, half = r.choice([(12, 7), (10, 6), (14, 8), (9, 5)])
    ages = [r.randint(1, low - 1), high, r.randint(high + 2, 60)]
    right = [0, full, full]
    if r.random() < 0.5:
        ages[1], right[1] = high - 1, half
    if r.random() < 0.4:
        ages[0], right[0] = low, half
    return whole([number(f"What is the output when the input is {age}?", want, check=want) for age, want in zip(ages, right)],
                 "This program works out the price of a ticket. The sign < means less than.\n\n" + code(f"""
INPUT age
IF age < {low} THEN
    price = 0
ELSE
    IF age < {high} THEN
        price = {half}
    ELSE
        price = {full}
    ENDIF
ENDIF
OUTPUT price
"""))


add("Programming", "Variables and data types", 2, words("Explain why a phone number should be stored as a string and not as an integer.", 2,
    ["it may start with 0, and an integer would lose the 0 at the front", "no calculations are done with a phone number", "it may contain spaces, brackets or a plus sign, which can't be stored in an integer"],
    "Phone numbers often start with 0, and an integer would lose it. You also never do sums with a phone number.", "it is too long, or strings are better"), only="programming")

add("Programming", "Arrays and subroutines", 2, words("Give three benefits of using subroutines (procedures and functions) in a large program.", 3,
    ["the code is written once and can be called many times, or it avoids repeating code", "the program is shorter", "each subroutine can be tested or fixed on its own", "the program is easier to read or understand", "different programmers can work on different subroutines at the same time", "a subroutine can be reused in other programs"],
    "Code can be written once and called many times. Each subroutine can be tested on its own. Different programmers can work on different subroutines at the same time.", "it is easier, or it makes the program run faster"), only="programming")

# ---------------------------------------------------------------- level 3


@ask("Programming", "Tracing code", 3, "programming")
def while_loop(r):
    start, add_on, stop = r.choice([(3, 4, 20), (2, 5, 20), (10, 6, 30), (1, 7, 25), (5, 8, 35), (4, 3, 15)])
    x, count, seen = start, 0, []
    while x < stop:
        x += add_on
        count += 1
        seen.append(x)
    return whole([number("What is the first number that the program outputs?", x, f"x changes from {start} to {seen[0]}, then {seen[1]}", f"stops only when x is {stop} or more", check=f"{start}+{count}*{add_on}"),
                  number("What is the second number that the program outputs?", count, check=f"({x}-{start})/{add_on}")],
                 "The sign < means less than.\n\n" + code(f"""
x = {start}
count = 0
WHILE x < {stop}
    x = x + {add_on}
    count = count + 1
ENDWHILE
OUTPUT x
OUTPUT count
"""))


@ask("Algorithms", "Searching and sorting", 3, "programming")
def bubble_pass(r):
    while True:
        items = r.sample(range(1, 10), 5)
        passes = swaps(items)
        first = passes[0] if passes else items
        moved = sum(a != b for a, b in zip(items, first))
        if len(passes) >= 2 and moved >= 3 and items[0] > items[1]:
            break
    start = [items[1], items[0], *items[2:]]
    return [number(f"A bubble sort is used to put this list in order, smallest first.\n\n{listed(items)}\n\nWrite the list after the first pass is complete.", listed(first),
                   f"swaps the first two numbers to start with, giving {listed(start)}", f"the largest number, {max(items)}, ends up last", form="words", accept=[" ".join(map(str, first)), "[" + listed(first) + "]"], hint="Put commas between the numbers.")]


add("Programming", "Errors and testing", 3,
    words("State the type of error in this program.", 1, ["logic error, or logical error"], "A logic error.", "syntax error"),
    words("Give an age for which the program outputs the wrong message.", 1, ["18"], "18.", "any other age"),
    words("Rewrite the line of code that has the error, so that the program works.", 1, ["IF age >= 18 THEN, or IF age > 17 THEN, or an IF line in any style that is true for 18 and over"], "IF age >= 18 THEN", "IF age = 18, or IF age > 18"),
    stem="This program should output \"You can vote\" for anyone who is 18 or older. The sign > means more than. Ages are whole numbers.\n\n" + code("""
INPUT age
IF age > 18 THEN
    OUTPUT "You can vote"
ELSE
    OUTPUT "Too young to vote"
ENDIF
"""), only="programming")

add("Programming", "Selection and iteration", 3, words("Write a program that asks the user for a score from 0 to 100. It should keep asking until the score is in this range, and then output \"Saved\". You can use pseudocode or a language you know.", 4,
    ["inputs a score and stores it in a variable", "uses a loop that can repeat as many times as needed, such as WHILE or REPEAT UNTIL", "checks for both kinds of wrong score: below 0 and above 100", "joins the two checks correctly, such as score < 0 OR score > 100, or score >= 0 AND score <= 100 for a score in the range", "asks for the score again each time the loop repeats", "outputs \"Saved\" only once the score is in the range, so never for a score such as -5 or 150"],
    "INPUT score\nWHILE score < 0 OR score > 100\n    INPUT score\nENDWHILE\nOUTPUT \"Saved\"", "an IF that only checks the score once"), only="programming")


@ask("Programming", "Errors and testing", 3, "programming")
def test_data(r):
    low, high, what = r.choice([(1, 50, "the number of tickets in an order"), (11, 18, "the age of a student"), (1, 31, "a day of the month"), (5, 20, "the length of a race in km"), (0, 40, "the mark in a test")])
    mid = (low + high) // 2
    return whole([words("Give one item of normal test data.", 1, [f"any whole number from {low} to {high}"], f"{mid}", "a word, or a number outside the range"),
                  words("Give one item of boundary test data.", 1, [f"a number at the edge of the range: {low} or {high}, or just outside it: {low - 1} or {high + 1}"], f"{high}", "a number in the middle of the range"),
                  words("Give one item of erroneous test data, which has the wrong data type.", 1, ["a word, letter or symbol, or anything that isn't a whole number, such as a decimal or an empty input"], "\"ten\"", "a whole number")],
                 f"A program asks the user to type {what}. It must accept only whole numbers from {low} to {high}.")


@ask("Algorithms", "Searching and sorting", 3, "programming")
def binary_search_steps(r):
    items = sorted(r.sample(range(3, 80), 7))
    at = r.choice([0, 2, 4, 6])
    path, low, high = [], 0, 6
    while True:
        mid = (low + high) // 2
        path.append(items[mid])
        if mid == at:
            break
        low, high = (mid + 1, high) if items[mid] < items[at] else (low, mid - 1)
    half = "right" if at > 3 else "left"
    return whole([number(f"A binary search looks for {items[at]}. Write down every item it checks, in order.", listed(path), f"starts with the middle item, {path[0]}", f"then checks {path[1]}, the middle of the {half} half", form="words", accept=[" ".join(map(str, path))], hint="Put commas between the numbers."),
                  words("State what must be true about a list before a binary search can be used on it.", 1, ["it must be sorted, or in order"], "It must be in order.", "it must be short, or it must be numbers")],
                 "Here is a list: " + listed(items))


add("Programming", "Arrays and subroutines", 3, claim("The local variable total is created inside a subroutine called addUp. Chloe says, \"I can use total anywhere in my program.\" Is Chloe correct?", False,
    ["a local variable can only be used inside the subroutine where it is created", "it only exists while the subroutine is running, or it is removed from memory when the subroutine ends", "to use the value elsewhere, the subroutine should return it, or a global variable could be used"],
    "No, because a local variable can only be used inside its own subroutine. It is removed from memory when the subroutine ends. She could return the value from addUp and store it in the main program.", "it would give an error"), only="programming")

add("Logic", "Logic", 3,
    words("Write a Boolean expression for A, using S, D, W and the operators AND and OR.", 2, ["joins the door part and the window part with OR", "S is joined with AND to the whole of the OR part, using brackets: S AND (D OR W)", "or writes the longer form in full: (S AND D) OR (S AND W)"], "A = S AND (D OR W)", "S AND D AND W. S AND D OR W has no brackets, so it only gets the point for OR"),
    number("What is the value of A when S = 1, D = 0 and W = 1? Answer 0 or 1.", 1, check="1*max(0,1)"),
    number("What is the value of A when S = 0, D = 1 and W = 1? Answer 0 or 1.", 0, check="0*max(1,1)"),
    stem="A burglar alarm sounds (A = 1) if it is switched on (S = 1) and either the door is open (D = 1) or the window is open (W = 1), or both are open.", only="programming")

add("Languages", "Languages and translators", 3, words("Most programs are written in high-level languages. Explain why some programmers still use a low-level language such as assembly language.", 3,
    ["it gives direct control of the hardware, such as registers or memory addresses", "the code can be made to run faster", "the code can take up less memory", "it is useful for embedded systems, device drivers or other devices with little memory or power"],
    "It gives direct control of the hardware, such as registers. The code can also be made to run faster and use less memory, which is useful for embedded systems.", "it is easier for the programmer"), only="programming")

# ---------------------------------------------------------------- level 4


@ask("Programming", "Arrays and subroutines", 4, "programming")
def count_over(r):
    limit = r.choice([10, 15, 20])
    while True:
        items = [r.randint(limit - 8, limit + 8) for _ in range(6)]
        n = sum(x > limit for x in items)
        if limit in items and 2 <= n <= 4 and len(set(items)) == 6:
            break
    want = [x for x in items if x > limit]
    return whole([number("What does the program output?", n, f"goes through every item in the array, or shows i going from 0 to 5", f"only the numbers more than {limit} add 1: {listed(want)}", check="+".join("1" for _ in want)),
                  words("Explain what the program does.", 2, ["it counts, or finds how many", f"the items it counts are the ones that are more than {limit}", f"it compares every item in the array with {limit}, one at a time"], f"It checks each number in the array and counts how many are more than {limit}.", "it adds up the numbers, or a line-by-line copy of the code")],
                 f"{INDEX} The loop runs with i = 0, 1, 2, 3, 4 and then 5. The sign > means more than.\n\n" + code(f"""
data = [{listed(items)}]
n = 0
FOR i = 0 TO 5
    IF data[i] > {limit} THEN
        n = n + 1
    ENDIF
NEXT i
OUTPUT n
"""))


@ask("Algorithms", "Searching and sorting", 4, "programming")
def merge_stages(r):
    while True:
        items = r.sample(range(1, 30), 8)
        if items[0] > items[1] and items[4] > items[5]:
            break
    pairs = [sorted(items[i:i + 2]) for i in range(0, 8, 2)]
    fours = [sorted(items[i:i + 4]) for i in (0, 4)]
    show_lists = lambda lists: " and ".join("[" + listed(p) + "]" for p in lists)
    return [words(f"Show and explain how a merge sort puts this list in order, smallest first.\n\n{listed(items)}", 4,
                  ["the list is split in half again and again", "it is split until there are eight lists with one item in each", f"the single items are merged into sorted pairs: {show_lists(pairs)}", f"the pairs are merged into sorted lists of four: {show_lists(fours)}", f"the two lists of four are merged into the final list: {listed(sorted(items))}", "when two lists are merged, the first items left in each list are compared and the smaller one is taken"],
                  f"The list is split in half again and again until each item is on its own. The items are merged into sorted pairs: {show_lists(pairs)}. The pairs are merged into fours: {show_lists(fours)}. These are merged to give {listed(sorted(items))}.", "swapping items that are next to each other, which is a bubble sort")]


add("Algorithms", "Searching and sorting", 4, words("Compare a linear search with a binary search.", 4,
    ["a linear search checks each item in turn from the start, but a binary search starts with the middle item", "a binary search gets rid of half of the items left each time, but a linear search gets rid of only one", "a binary search needs a sorted list, but a linear search works on a list in any order", "a binary search is usually much faster (needs fewer checks) on a long list", "a linear search is simpler to write in code", "a linear search can be just as good, or better, for a short list or if the item is near the start"],
    "A linear search checks each item in turn, but a binary search starts with the middle item. A binary search gets rid of half the items each time. It needs a sorted list, but a linear search works on any list. For a long list, a binary search is usually much faster.", "one is better, with no reason"), only="programming")

add("Programming", "Selection and iteration", 4, words("Write a program that lets the user input 10 temperatures, one at a time, and then outputs the mean (average) temperature. You can use pseudocode or a language you know.", 5,
    ["sets a total to 0 before the loop", "uses a loop that repeats 10 times", "inputs a temperature inside the loop", "adds each temperature to the total inside the loop", "divides the total by 10", "works out the mean after all 10 temperatures have been added, not each time", "outputs the mean"],
    "total = 0\nFOR i = 1 TO 10\n    INPUT temp\n    total = total + temp\nNEXT i\nOUTPUT total / 10", "ten separate inputs with no loop"), only="programming")


@ask("Programming", "Arrays and subroutines", 4, "programming")
def function_calls(r):
    k, c = r.choice([2, 3, 4]), r.choice([1, 5, 6])
    a, b = r.sample([2, 3, 4, 5, 7], 2)
    fa, fb = a * k + c, b * k + c
    return whole([number("What does the program output?", fa + fb, f"work({a}) returns {fa}", f"work({b}) returns {fb}", check=f"{a}*{k}+{c}+{b}*{k}+{c}"),
                  words("In this program, n is a parameter. State what a parameter is.", 1, ["a value, or a variable, that is passed into a subroutine when it is called"], "It is a value that is passed into the subroutine when it is called.", "a variable, or the value that is returned")],
                 "Here is a program with a function. The sign * means multiply.\n\n" + code(f"""
FUNCTION work(n)
    answer = n * {k} + {c}
    RETURN answer
ENDFUNCTION
x = work({a})
y = work({b})
OUTPUT x + y
"""))


add("Programming", "Errors and testing", 4, words("A programmer writes a program that asks customers for their name, email address and date of birth, and stores them. Explain how the programmer can make the program robust, secure and easy to maintain.", 5,
    ["use validation, so that data that doesn't make sense is rejected", "gives a suitable example, such as a presence check on the name, or a format check on the email address, or a range check on the date of birth", "ask for the email address to be typed twice (verification), to spot typing mistakes", "plan for unexpected inputs or misuse, so that the program doesn't crash", "use authentication, such as a username and password, so only allowed people can see the data", "use comments, so that other programmers understand the code", "use sensible names for variables and subroutines, or indentation, so the code is easier to read", "use subroutines, so parts can be tested, fixed or changed on their own"],
    "Validation should reject data that doesn't make sense, such as using a range check on the date of birth. The email address could be typed twice to spot mistakes. Staff should log in with a username and password, so only allowed people see the data. Comments help other programmers to understand the code. Sensible variable names make it easier to read.", "write good code, or test it"), only="programming")

add("Languages", "Languages and translators", 4, words("Compare compilers and interpreters.", 5,
    ["a compiler translates the whole program in one go, but an interpreter translates one line at a time", "a compiler makes a file of machine code (an executable) that can be run again, but an interpreter does not", "a compiled program usually runs faster, because it has already been translated", "a compiled program does not need the compiler to run, but an interpreted program needs the interpreter every time", "a compiler reports errors after checking the whole program, but an interpreter stops at the first error it reaches", "an interpreter is useful while writing or testing a program, but a compiler is useful for the finished program", "a compiled program can be shared without giving away the source code, but an interpreted program usually can't", "both translate high-level code so that a computer can run it"],
    "A compiler translates the whole program in one go, but an interpreter does one line at a time. A compiler makes an executable file, so the program can run without the compiler, but an interpreted program needs the interpreter each time. Compiled programs usually run faster. An interpreter stops at the first error, which helps when testing, but a compiler lists errors after checking the whole program. Compiled programs can be shared without giving away the source code.", "one is faster, without saying which or why"), only="programming")

add("Programming", "Errors and testing", 4, words("Describe four ways to make this program easier for another programmer to read and maintain.", 4,
    ["use meaningful names for the variables, such as price or quantity, instead of a, b and c", "add comments to explain what the code does", "indent the lines inside the IF statement", "use a named constant for 1.2 or 100, so its meaning is clear or it can be changed in one place", "put the calculation in a subroutine with a sensible name", "add messages to the INPUT and OUTPUT lines, so it is clear what each value is", "use blank lines to separate the sections of the program"],
    "Give the variables meaningful names, such as price instead of a. Add comments to explain each step. Indent the lines inside the IF statement. Store 1.2 in a constant with a clear name, so that it can be changed in one place.", "make it shorter, or make it neater"),
    stem="This program works out the cost of an order. The sign * means multiply, and > means more than.\n\n" + code("""
INPUT a
INPUT b
c = a * b * 1.2
IF c > 100 THEN
c = c - 10
ENDIF
OUTPUT c
"""), only="programming")


@ask("Programming", "Tracing code", 4, "programming")
def digit_sum(r):
    a, b, c = r.randint(2, 9), r.randint(1, 9), r.randint(1, 9)
    n = a * 100 + b * 10 + c
    return whole([number("What does the program output?", a + b + c, f"the first time round, total is {c} and n is {a * 10 + b}", f"the second time round, total is {c + b} and n is {a}", "the third time round n becomes 0, so the loop stops", check=f"{a}+{b}+{c}")],
                 "DIV gives the whole number part of a division. MOD gives the remainder. The sign > means more than.\n\n" + code(f"""
n = {n}
total = 0
WHILE n > 0
    total = total + (n MOD 10)
    n = n DIV 10
ENDWHILE
OUTPUT total
"""))


# ---------------------------------------------------------------- level 5

add("Programming", "Arrays and subroutines", 5, words("Write a program that finds and outputs the highest score in the array, and the name of the player who got it. You can use pseudocode or a language you know. The program must still work if the scores are changed.", 6,
    ["sets a starting value for the highest score, such as the first score in the array, or a very low number", "uses a loop to go through the whole array", "the loop covers every index from 0 to 7 (or from 1, if it starts with the first score)", "compares each score with the highest so far, using IF", "changes the highest score when a bigger one is found", "stores the index (or the name) of the player with the highest score at the same time", "uses the same index in both arrays to match the player to the score", "outputs both the highest score and the player's name after the loop"],
    "best = 0\nFOR i = 1 TO 7\n    IF scores[i] > scores[best] THEN\n        best = i\n    ENDIF\nNEXT i\nOUTPUT names[best], scores[best]\n\nThe variable best is the index of the highest score so far. It starts at 0, the first player.", "just writing the highest score as a number, such as OUTPUT 71"),
    stem="Two arrays hold the names and scores of 8 players in a game. The player in names[0] got the score in scores[0], and so on.\n\n" + code("""
names = ["Ada", "Ben", "Cy", "Dev", "Eve", "Fay", "Gus", "Hal"]
scores = [34, 52, 18, 71, 45, 66, 29, 50]
"""), only="programming")


@ask("Programming", "Arrays and subroutines", 5, "programming")
def two_d_array(r):
    marks = [[r.randint(2, 9) for _ in range(3)] for _ in range(3)]
    col, row = r.choice([0, 1, 2]), r.choice([1, 2])
    other = r.choice([c for c in (0, 1, 2) if c not in (col, row)])
    while marks[row][other] == marks[other][row]:
        marks[row][other] = r.randint(2, 9)
    down = [m[col] for m in marks]
    rows = ",\n         ".join("[" + listed(m) + "]" for m in marks)
    return whole([number(f"What is stored in marks[{row}][{other}]?", marks[row][other], check=marks[row][other]),
                  number("What does the program output?", sum(down) * 2, f"the first number added is {down[0]}", f"adds {down[1]} and {down[2]} from the other two rows", "multiplies the total by 2 after the loop, not inside it", check=f"({'+'.join(map(str, down))})*2")],
                 "In marks[1][2], the 1 is the row and the 2 is the column. Rows and columns are numbered from 0. The loop runs with r = 0, 1 and then 2. The sign * means multiply.\n\n" + code(f"""
marks = [{rows}]
total = 0
FOR r = 0 TO 2
    total = total + marks[r][{col}]
NEXT r
total = total * 2
OUTPUT total
"""))


add("Algorithms", "Searching and sorting", 5, words("Explain how a bubble sort works, and why a merge sort is usually a better choice for a very long list.", 6,
    ["a bubble sort starts at the beginning and compares the first two items", "if they are in the wrong order, they are swapped", "it moves along one place and compares the next pair, until it reaches the end of the list (one pass)", "it repeats the passes until there are no swaps in a whole pass", "after each pass, the largest item left is in its correct place", "a merge sort splits the list into single items, then merges them back together in order", "a merge sort needs far fewer comparisons on a long list, or is much faster", "the time for a bubble sort grows very quickly as the list gets longer, because it needs many passes"],
    "A bubble sort compares the first two items and swaps them if they are in the wrong order. It then moves along and compares the next pair until the end of the list. It repeats this until a whole pass has no swaps. A merge sort splits the list into single items and merges them back in order. For a long list a bubble sort needs a huge number of passes, but a merge sort needs far fewer comparisons, so it is much faster.", "merge sort is better or more modern"), only="programming")

add("Programming", "Errors and testing", 5, words("This program should ask for 5 prices, then output the total and the mean. Find three errors. For each one, give the line number and write the correct line.", 6,
    ["line 1 should set the total to 0: total = 0", "line 2 should repeat 5 times: FOR i = 1 TO 5, or i = 0 TO 4", "line 4 should add the price to the total: total = total + price", "line 7 should divide by 5: mean = total / 5"],
    "Line 1 should be total = 0. Line 2 should be FOR i = 1 TO 5. Line 4 should be total = total + price.", "naming a line without correcting it", each=2),
    stem="In this program, FOR i = 1 TO 4 repeats 4 times.\n\n" + code("""
1  total = 1
2  FOR i = 1 TO 4
3      INPUT price
4      total = price
5  NEXT i
6  OUTPUT total
7  mean = total / 4
8  OUTPUT mean
"""), only="programming")


@ask("Algorithms", "Searching and sorting", 5, "programming")
def most_checks(r):
    p = r.choice([5, 6, 7, 8, 9, 10])
    n = 2 ** p - 1
    halves = [2 ** i - 1 for i in range(p - 1, 0, -1)]
    return whole([number("What is the largest number of names that a linear search might have to check?", n, unit="names", check=n),
                  number("What is the largest number of names that a binary search might have to check?", p, f"halves the list each time: {n}, then {halves[0]}, then {halves[1]} and so on", unit="names", check="+".join("1" for _ in range(p))),
                  words("A different list of names is in no particular order. Explain why it might not be worth using a binary search to look for just one name.", 2, ["the list would have to be sorted first", "sorting the list takes time, or takes longer than one linear search", "a linear search works on a list that isn't in order"],
                        "The list would have to be sorted first, and this would take longer than doing one linear search.", "binary search is harder")],
                 f"A list holds {n} different names, sorted into alphabetical order.")


add("Programming", "Selection and iteration", 5, words("Write a program that asks for a password. If it matches the correct password, \"computer42\", it outputs \"Welcome\" and stops asking. The user has at most 3 tries, and if all 3 are wrong it outputs \"Locked\". You can use pseudocode or a language you know.", 6,
    ["keeps count of the tries, with a variable that goes up by 1 each time, or with a FOR loop", "inputs the password inside the loop, or before the loop and again inside it", "compares the input with \"computer42\"", "outputs \"Welcome\" when the password is correct", "has a way to end the loop early, such as a Boolean variable, a loop condition that checks the password, or a break", "does not ask for another password after a correct one", "allows no more than 3 tries, and not fewer if they are all wrong", "outputs \"Locked\" only when all 3 tries were wrong"],
    "tries = 0\nguess = \"\"\nWHILE tries < 3 AND guess != \"computer42\"\n    INPUT guess\n    tries = tries + 1\nENDWHILE\nIF guess == \"computer42\" THEN\n    OUTPUT \"Welcome\"\nELSE\n    OUTPUT \"Locked\"\nENDIF\n\nHere != means \"is not equal to\" and == means \"is equal to\".", "a program that only asks once"), only="programming")


@ask("Programming", "Tracing code", 5, "programming")
def take_away_loop(r):
    a, b = r.choice([(35, 25), (32, 20), (36, 28), (25, 35), (20, 32), (40, 28), (21, 15), (40, 25)])
    x, y, seen = a, b, []
    while x != y:
        if x > y:
            x -= y
        else:
            y -= x
        seen.append((x, y))
    steps = [f"after the first time round, a = {seen[0][0]} and b = {seen[0][1]}", f"after the second time round, a = {seen[1][0]} and b = {seen[1][1]}", "keeps going until a and b are equal, or stops as soon as they are equal"]
    return whole([number("What does the program output?", x, *steps, check=f"{a}-{a - x}"),
                  words(f"The program always outputs the same type of number for any two whole numbers above 0. State how the output is linked to {a} and {b}.", 1, [f"it is the highest common factor, or the biggest number that divides exactly into both {a} and {b}"], f"It is the highest common factor of {a} and {b}.", "it is the difference between them")],
                 "The sign != means \"is not equal to\", and > means more than.\n\n" + code(f"""
a = {a}
b = {b}
WHILE a != b
    IF a > b THEN
        a = a - b
    ELSE
        b = b - a
    ENDIF
ENDWHILE
OUTPUT a
"""))


add("Programming", "Errors and testing", 5, words("A cinema's program asks for a customer's age, which must be a whole number from 0 to 120, and outputs \"Child\" for ages under 16 or \"Adult\" for 16 and over. Explain how the program should be tested. Include examples of test data and what should happen for each.", 6,
    ["test while the program is being written (iterative testing), so that errors are found early", "test the whole program at the end (final or terminal testing), to check that it all works together", "use normal data, with an example such as 30, which should output \"Adult\", or 8, which should output \"Child\"", "use boundary data at 16, such as 15 giving \"Child\" or 16 giving \"Adult\"", "use boundary data at the ends of the range, such as 0 and 120 being accepted", "use data that is just outside the range, such as -1 or 121, which should be rejected", "use erroneous data of the wrong type, such as \"ten\", which should be rejected without a crash", "write a test plan with the expected result, then compare it with the actual result", "fix any errors, then run the tests again"],
    "Test parts of the program while it is being written, so errors are found early, and test the whole program at the end. Use normal data such as 30, which should output Adult. Use boundary data such as 15, which should output Child, and 0 and 120, which should both be accepted. Use 121, which should be rejected. Use erroneous data such as \"ten\", which should be rejected without a crash. Compare each result with the expected one.", "try some numbers and see if it works"), only="programming")


@ask("Logic", "Logic", 5, "programming")
def three_inputs(r):
    said, f, how = r.choice([
        ("(A OR B) AND (NOT C)", lambda a, b, c: max(a, b) * (1 - c), "max({a},{b})*(1-{c})"),
        ("(A AND B) OR (NOT C)", lambda a, b, c: max(a * b, 1 - c), "max({a}*{b},1-{c})"),
        ("A AND (B OR C)", lambda a, b, c: a * max(b, c), "{a}*max({b},{c})"),
        ("(NOT A) AND (B OR C)", lambda a, b, c: (1 - a) * max(b, c), "(1-{a})*max({b},{c})"),
        ("NOT (A AND B) AND C", lambda a, b, c: (1 - a * b) * c, "(1-{a}*{b})*{c}"),
        ("A OR (B AND C)", lambda a, b, c: max(a, b * c), "max({a},{b}*{c})")])
    every = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    rows = r.sample(every, 2)
    ones = [e for e in every if f(*e)]
    found = "; ".join(f"A={a} B={b} C={c}" for a, b, c in ones[:2])
    return whole([number("How many rows does the full truth table need, not counting the headings?", 8, unit="rows", check="2**3"),
                  *[number(f"What is the value of Q when A = {a}, B = {b} and C = {c}? Answer 0 or 1.", f(a, b, c), check=how.format(a=a, b=b, c=c)) for a, b, c in rows],
                  number("In how many rows of the full truth table is Q equal to 1?", len(ones), f"finds at least two correct rows where Q is 1, such as {found}", unit="rows", check="+".join("1" for _ in ones))],
                 f"A logic circuit has three inputs: A, B and C. Its output is Q = {said}")
