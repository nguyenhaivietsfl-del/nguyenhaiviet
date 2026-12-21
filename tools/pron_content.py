# -*- coding: utf-8 -*-
"""Ngân hàng câu ĐÚNG/SAI – Sound to Speech: A practical course in English Pronunciation
(Trần Thị Phương, SFL-TNU). Mỗi "fact" có 2 phiên bản: câu ĐÚNG và câu SAI.

Cú pháp câu: "... {phần đúng|phần sai} ..."  → phần trước dấu | tạo câu ĐÚNG, phần sau tạo câu SAI.
Mức độ: NB = nhận biết · TH = thông hiểu · VD = vận dụng · VDC = vận dụng cao.
"""

UNITS = []

def unit(n, title, desc):
    u = {"n": n, "title": title, "desc": desc, "facts": []}
    UNITS.append(u)
    return u

def F(u, lv, s, x):
    u["facts"].append((lv, s, x))

# ---------- bộ sinh câu vận dụng từ dữ liệu đã kiểm tra ----------
def vowel(u, word, tr, right, wrong, lv="VD", which="vowel sound"):
    F(u, lv, "The %s in '%s' is {/%s/|/%s/}." % (which, word, right, wrong), "%s /%s/ – âm /%s/." % (word, tr, right))

def sound(u, word, letters, tr, right, wrong, lv="VD"):
    F(u, lv, "The '%s' in '%s' is pronounced {/%s/|/%s/}." % (letters, word, right, wrong), "%s /%s/ – '%s' đọc là /%s/." % (word, tr, letters, right))

ORD = ["first", "second", "third", "fourth", "fifth"]
def stress(u, word, tr, k, wrongk, lv="VD"):
    F(u, lv, "'%s' is stressed on the {%s|%s} syllable." % (word, ORD[k - 1], ORD[wrongk - 1]), "%s /%s/ – trọng âm rơi vào âm tiết thứ %d." % (word, tr, k))

NUM = ["", "one", "two", "three", "four", "five", "six"]
def syl(u, word, tr, n, wrong, lv="VD"):
    F(u, lv, "'%s' has {%s|%s} syllable%s." % (word, NUM[n], NUM[wrong], "" if (n == 1 and wrong == 1) else "s"),
      "%s /%s/ có %d nguyên âm (âm) → %d âm tiết." % (word, tr, n, n))

ED_WHY = {"t": "động từ tận cùng bằng âm vô thanh (không phải /t/)", "d": "động từ tận cùng bằng âm hữu thanh (không phải /d/) hoặc nguyên âm",
          "ɪd": "động từ tận cùng bằng /t/ hoặc /d/"}
def ed(u, word, tr, right, wrong, lv="VD"):
    F(u, lv, "The -ed ending in '%s' is pronounced {/%s/|/%s/}." % (word, right, wrong), "%s /%s/ – đuôi -ed đọc /%s/ vì %s." % (word, tr, right, ED_WHY[right]))

S_WHY = {"s": "từ tận cùng bằng âm vô thanh /p, t, k, f, θ/", "z": "từ tận cùng bằng âm hữu thanh hoặc nguyên âm",
         "ɪz": "từ tận cùng bằng /s, z, ʃ, ʒ, tʃ, dʒ/"}
def es(u, word, tr, right, wrong, lv="VD"):
    F(u, lv, "The -s/-es ending in '%s' is pronounced {/%s/|/%s/}." % (word, right, wrong), "%s /%s/ – đuôi -s/-es đọc /%s/ vì %s." % (word, tr, right, S_WHY[right]))

def link(u, phrase, right, lv="VD"):
    wrong = "w" if right == "j" else "j"
    why = "từ trước tận cùng bằng /iː/, /eɪ/ hoặc /aɪ/" if right == "j" else "từ trước tận cùng bằng /uː/, /əʊ/ hoặc /aʊ/"
    F(u, lv, "In '%s', a linking {/%s/|/%s/} is added between the words." % (phrase, right, wrong), "%s → nối bằng /%s/ vì %s và từ sau bắt đầu bằng nguyên âm." % (phrase, right, why))


# =====================================================================
u = unit(1, "Unit 1: Introduction to English Pronunciation", "Bảng ký hiệu ngữ âm · Đường phát âm · Các cơ quan cấu âm")
F(u, "NB", "The Latin alphabet used to write English has {26|24} letters.", "Bảng chữ cái Latinh có 26 chữ cái: 5 nguyên âm, 21 phụ âm.")
F(u, "NB", "Of the 26 letters, {5|7} are vowel letters.", "5 chữ cái nguyên âm (a, e, i, o, u) và 21 chữ cái phụ âm.")
F(u, "NB", "According to Dauer (1993), American English has at least {44|26} different sounds.", "Ít nhất 44 âm: 20 nguyên âm và 24 phụ âm.")
F(u, "NB", "American English has about 20 vowel sounds and {24|30} consonant sounds.", "20 nguyên âm + 24 phụ âm = 44 âm (Dauer, 1993).")
F(u, "NB", "In the phonemic alphabet, each symbol represents {one single|more than one} sound.", "Mỗi ký hiệu ngữ âm tương ứng với đúng một âm.")
F(u, "NB", "In this course, phonemic symbols are written between {slashes / /|brackets ( )}.", "Phiên âm âm vị đặt giữa hai dấu gạch chéo / /.")
F(u, "NB", "Sounds made with the two lips in contact are called {bilabial|labiodental} sounds.", "Hai môi chạm nhau → âm môi–môi (bilabial), ví dụ /p, b, m/.")
F(u, "NB", "Sounds made with the lower lip touching the upper teeth are called {labiodental|bilabial} sounds.", "Môi dưới chạm răng trên → âm môi–răng (labiodental), ví dụ /f, v/.")
F(u, "NB", "Sounds made with the tongue touching the front teeth are called {dental|velar} sounds.", "Lưỡi chạm răng cửa → âm răng (dental), ví dụ /θ, ð/.")
F(u, "NB", "The alveolar ridge is between the top front teeth and the {hard palate|soft palate}.", "Lợi (alveolar ridge) nằm giữa răng cửa trên và ngạc cứng.")
F(u, "NB", "The soft palate is also called the {velum|tooth ridge}.", "Ngạc mềm = velum.")
F(u, "NB", "/k/ and /g/ are {velar|alveolar} consonants.", "Cuống lưỡi chạm ngạc mềm (velum) → âm ngạc mềm (velar).")
F(u, "NB", "The hard palate is often called 'the {roof of the mouth|tooth ridge}'.", "Ngạc cứng thường được gọi là 'vòm miệng' (roof of the mouth).")
F(u, "NB", "The parts of the tongue are tip, blade, front, back and {root|velum}.", "Lưỡi gồm: đầu (tip), mặt (blade), trước (front), sau (back), gốc (root).")
F(u, "NB", "The speech pathway starts in the {lungs|nose}, where the air stream begins.", "Luồng hơi bắt đầu từ phổi rồi đi qua miệng hoặc mũi.")
F(u, "NB", "Nasal sounds such as /m/, /n/ and /ŋ/ need air to flow through the {nasal cavity|mouth only}.", "Âm mũi: hơi thoát qua khoang mũi khi ngạc mềm hạ xuống.")
F(u, "TH", "English spelling {does not represent|represents} modern pronunciation very well.", "Chính tả tiếng Anh phức tạp, không phản ánh tốt cách phát âm hiện nay.")
F(u, "TH", "'to', 'too' and 'two' show that {one sound can be spelled in different ways|one letter always gives one sound}.", "Ba từ cùng âm /tuː/ nhưng viết khác nhau.")
F(u, "TH", "'cat' /kæt/ and 'cut' /kʌt/ show that different sounds {are written with different symbols|share one symbol} in transcription.", "Phiên âm: âm khác nhau → ký hiệu khác nhau.")
F(u, "TH", "A word in phonemic transcription is {always|not always} pronounced exactly as it is written.", "Phiên âm luôn đọc đúng như viết vì mỗi âm luôn dùng cùng một ký hiệu.")
F(u, "TH", "When the velum is raised, air {cannot|can} escape through the nose.", "Ngạc mềm nâng lên chặn khoang mũi → hơi chỉ ra đường miệng.")
F(u, "TH", "/p/, /b/ and /m/ are all made by stopping the air with {the lips|the alveolar ridge}.", "Cả ba âm đều là âm hai môi.")
F(u, "TH", "/t/, /d/, /n/ and /l/ are made with the tongue tip on {the alveolar ridge|the soft palate}.", "Đầu lưỡi chạm lợi → âm lợi (alveolar).")
F(u, "TH", "/k/, /g/ and /ŋ/ are made with the {back|tip} of the tongue touching the soft palate.", "Cuống lưỡi chạm ngạc mềm.")
F(u, "TH", "'woman' and 'women' show that {the same letter can stand for different sounds|spelling always matches sound}.", "Chữ 'o' đọc /ʊ/ trong woman nhưng /ɪ/ trong women.")
F(u, "TH", "Changing the position of the tongue and lips changes the air stream and {produces different sounds|has no effect}.", "Vị trí các cơ quan cấu âm khác nhau tạo ra các âm khác nhau.")
for w, l, tr, r, x in [("pressure", "ss", "ˈpreʃə", "ʃ", "s"), ("nature", "t", "ˈneɪtʃə", "tʃ", "t"), ("usually", "s", "ˈjuːʒuəli", "ʒ", "z"),
                       ("graduate", "d", "ˈɡrædʒuət", "dʒ", "d"), ("author", "th", "ˈɔːθə", "θ", "ð"), ("laugh", "gh", "lɑːf", "f", "ɡ"),
                       ("of", "f", "ɒv", "v", "f"), ("mother", "th", "ˈmʌðə", "ð", "θ"), ("city", "c", "ˈsɪti", "s", "k"), ("bank", "n", "bæŋk", "ŋ", "n"),
                       ("school", "ch", "skuːl", "k", "tʃ"), ("special", "c", "ˈspeʃl", "ʃ", "s"), ("beige", "g", "beɪʒ", "ʒ", "dʒ"),
                       ("phone", "ph", "fəʊn", "f", "p"), ("agent", "g", "ˈeɪdʒənt", "dʒ", "ɡ"), ("breathe", "th", "briːð", "ð", "θ")]:
    sound(u, w, l, tr, r, x)
F(u, "VD", "/θɪŋ/ is the transcription of {'thing'|'think'}.", "think = /θɪŋk/; thing = /θɪŋ/.")
F(u, "VD", "/tʃek/ is the transcription of {'check'|'cheek'}.", "cheek = /tʃiːk/; check = /tʃek/.")
F(u, "VD", "/maʊθ/ is the transcription of {'mouth'|'mouse'}.", "mouse = /maʊs/; mouth = /maʊθ/.")
F(u, "VD", "/kʊd/ is the transcription of {'could'|'cool'}.", "could = /kʊd/ (chữ l câm); cool = /kuːl/.")
F(u, "VD", "/dʒʌdʒ/ is the transcription of {'judge'|'church'}.", "church = /tʃɜːtʃ/; judge = /dʒʌdʒ/.")
F(u, "VD", "/əˈnʌðə/ is the transcription of {'another'|'other'}.", "other = /ˈʌðə/; another = /əˈnʌðə/.")
F(u, "VD", "/ˈbɜːθdeɪ/ is the transcription of {'birthday'|'Thursday'}.", "Thursday = /ˈθɜːzdeɪ/; birthday = /ˈbɜːθdeɪ/.")
F(u, "VDC", "/ˌpɑː.pjəˈleɪ.ʃən/ (population) has its primary stress on the {third|first} syllable.", "Dấu ˈ đặt trước âm tiết 'leɪ' (thứ 3); dấu ˌ ở âm tiết 1 là trọng âm phụ.")
F(u, "VDC", "/ðæts nɒt ə ɡʊd rɪzn/ means 'That's not a good {reason|raisin}'.", "raisin = /ˈreɪzn/; reason = /ˈriːzn/ (BrE) – trong sách ghi /rɪzn/.")
F(u, "VDC", "In /aɪ θɪŋk aɪ lʌv ɪm/, the form /ɪm/ stands for {'him'|'them'}.", "'him' ở dạng yếu mất /h/ → /ɪm/; 'them' dạng yếu là /ðəm/.")
F(u, "VDC", "In /ðeɪ kɑːnt spiːk tə ðə ˈtiːtʃə/, 'to' is in its {weak|strong} form.", "/tə/ là dạng yếu của 'to' (dạng mạnh /tuː/).")
F(u, "VDC", "'four' and 'pore' differ in place: /f/ is {labiodental|bilabial} and /p/ is bilabial.", "/f/: môi dưới + răng trên; /p/: hai môi.")
F(u, "VDC", "'thought' and 'taught' differ because /θ/ is {dental|alveolar} and /t/ is alveolar.", "/θ/: đầu lưỡi chạm răng; /t/: đầu lưỡi chạm lợi.")
F(u, "VDC", "'vest' and 'west' differ because /v/ uses {the lower lip and upper teeth|both rounded lips}.", "/v/ là âm môi–răng; /w/ tròn hai môi.")
F(u, "VDC", "/wiː nɪd səm ˈmʌni/ means 'We need some {money|many}'.", "many = /ˈmeni/; money = /ˈmʌni/.")
F(u, "VDC", "In /ʃiːz ə ˈbjuːtɪfəl ɡɜːl/, the article 'a' is pronounced in its {weak form /ə/|strong form /eɪ/}.", "Mạo từ 'a' thường ở dạng yếu /ə/.")

# =====================================================================
u = unit(2, "Unit 2: Vowel Sounds 1, Syllables", "Nguyên âm trước /iː/, /ɪ/, /e/, /æ/ · Âm tiết · Trọng âm chính, phụ")
F(u, "NB", "/iː/, /ɪ/, /e/ and /æ/ are {front|back} vowels.", "Nguyên âm trước: lưỡi đưa về phía trước khoang miệng.")
F(u, "NB", "For front vowels, the lips are more or less {spread|rounded}.", "Môi hơi dàn ra khi phát âm nguyên âm trước.")
F(u, "NB", "/iː/ is a {long|short} vowel.", "/iː/ là nguyên âm dài.")
F(u, "NB", "/ɪ/ is a {short|long} vowel.", "/ɪ/ là nguyên âm ngắn.")
F(u, "NB", "For /iː/, the lips are spread, {like making a smile|tightly rounded}.", "Môi dàn như đang cười, lưỡi căng và cao.")
F(u, "NB", "For /ɪ/, the tongue is relaxed and high, but {not as high|higher} than for /iː/.", "Lưỡi thả lỏng, cao nhưng không cao bằng /iː/.")
F(u, "NB", "To make /e/, start from /ɪ/ and open your mouth {a little more|a little less}.", "Từ /ɪ/ mở miệng rộng hơn một chút → /e/.")
F(u, "NB", "To make /æ/, start from /e/ and open your mouth {a little more|a little less}.", "Từ /e/ mở miệng rộng hơn một chút → /æ/.")
F(u, "NB", "A syllable is a '{beat|letter}' of a word.", "Âm tiết là một 'nhịp' của từ.")
F(u, "NB", "The centre of a syllable is usually a {vowel|consonant} sound.", "Hạt nhân âm tiết thường là nguyên âm.")
F(u, "NB", "Dictionaries place the stress mark ˈ {before|after} the syllable with primary stress.", "Dấu ˈ đặt TRƯỚC âm tiết mang trọng âm chính.")
F(u, "NB", "The vowel in an unstressed syllable is usually reduced to {/ə/|/iː/}.", "Nguyên âm không nhấn thường rút gọn thành /ə/.")
F(u, "NB", "Compound nouns have primary stress on the {first|second} noun.", "Danh từ ghép: trọng âm chính ở danh từ đầu, trọng âm phụ ở danh từ sau.")
F(u, "TH", "The number of syllables in a word is usually the number of {vowel sounds|vowel letters}.", "Đếm âm nguyên âm, không đếm chữ cái nguyên âm.")
F(u, "TH", "'worked' /wɜːkt/ has two vowel letters but {one|two} syllable(s).", "Chỉ có 1 âm nguyên âm /ɜː/ → 1 âm tiết.")
F(u, "TH", "'different' /ˈdɪfrənt/ has three vowel letters but {two|three} syllables.", "Chỉ có 2 âm nguyên âm → 2 âm tiết.")
F(u, "TH", "Listeners use the {stressed|unstressed} syllable to identify words.", "Âm tiết nhấn là âm tiết quan trọng nhất để nhận diện từ.")
F(u, "TH", "The vowel in a stressed syllable is {longer|shorter} than vowels in other syllables.", "Nguyên âm nhấn dài hơn, có thể to, rõ và cao giọng hơn.")
F(u, "TH", "A stressed vowel may be pronounced on a {higher|lower} pitch.", "Âm tiết nhấn thường có cao độ (pitch) cao hơn.")
F(u, "TH", "Vowels with secondary stress {are not|are} reduced to /ə/.", "Trọng âm phụ: nguyên âm không bị rút gọn, nhưng cao độ thấp hơn trọng âm chính.")
F(u, "TH", "Secondary stress is said on a {lower|higher} pitch than primary stress.", "Trọng âm phụ thấp giọng hơn và có thể ngắn hơn trọng âm chính.")
F(u, "TH", "The alternation of long stressed and short unstressed syllables is {a key to|not important for} natural English.", "Xen kẽ âm tiết dài (nhấn) – ngắn (không nhấn) tạo nên tiếng Anh tự nhiên.")
F(u, "TH", "'sheep' and 'ship' are a minimal pair because they differ in {only one sound|two sounds}.", "Cặp tối thiểu: hai từ chỉ khác nhau đúng một âm (/iː/ – /ɪ/).")
F(u, "TH", "'pen' and 'pan' differ in the vowels {/e/ and /æ/|/ɪ/ and /e/}.", "pen /pen/ – pan /pæn/.")
F(u, "TH", "'leave' and 'live' differ in {vowel length /iː/–/ɪ/|the final consonant}.", "leave /liːv/ – live /lɪv/.")
for w, tr, r, x in [("sheep", "ʃiːp", "iː", "ɪ"), ("ship", "ʃɪp", "ɪ", "iː"), ("peel", "piːl", "iː", "ɪ"), ("pill", "pɪl", "ɪ", "iː"),
                    ("cheap", "tʃiːp", "iː", "ɪ"), ("chip", "tʃɪp", "ɪ", "iː"), ("reach", "riːtʃ", "iː", "ɪ"), ("rich", "rɪtʃ", "ɪ", "iː"),
                    ("steal", "stiːl", "iː", "ɪ"), ("still", "stɪl", "ɪ", "iː"), ("bread", "bred", "e", "æ"), ("Brad", "bræd", "æ", "e"),
                    ("men", "men", "e", "æ"), ("man", "mæn", "æ", "e"), ("said", "sed", "e", "eɪ"), ("any", "ˈeni", "e", "æ"),
                    ("head", "hed", "e", "iː"), ("sand", "sænd", "æ", "e"), ("send", "send", "e", "æ"), ("jam", "dʒæm", "æ", "e"),
                    ("busy", "ˈbɪzi", "ɪ", "e"), ("key", "kiː", "iː", "eɪ"), ("people", "ˈpiːpl", "iː", "e")]:
    vowel(u, w, tr, r, x, which="vowel sound" if w not in ("busy", "any", "people") else "stressed vowel")
for w, tr, n, x in [("freedom", "ˈfriːdəm", 2, 3), ("government", "ˈɡʌvənmənt", 3, 4), ("approval", "əˈpruːvl", 3, 2), ("tomato", "təˈmɑːtəʊ", 3, 2),
                    ("arrive", "əˈraɪv", 2, 1), ("competition", "ˌkɒmpəˈtɪʃn", 4, 5), ("curious", "ˈkjʊəriəs", 3, 2), ("authority", "ɔːˈθɒrəti", 4, 3),
                    ("business", "ˈbɪznəs", 2, 3), ("page", "peɪdʒ", 1, 2), ("please", "pliːz", 1, 2), ("manager", "ˈmænɪdʒə", 3, 2),
                    ("positive", "ˈpɒzətɪv", 3, 4), ("essay", "ˈeseɪ", 2, 1), ("interesting", "ˈɪntrəstɪŋ", 3, 4), ("Saturday", "ˈsætədeɪ", 3, 2),
                    ("Wednesday", "ˈwenzdeɪ", 2, 3), ("lines", "laɪnz", 1, 2), ("houses", "ˈhaʊzɪz", 2, 1), ("alphabet", "ˈælfəbet", 3, 2)]:
    syl(u, w, tr, n, x)
for w, tr, k, x in [("government", "ˈɡʌvənmənt", 1, 2), ("approval", "əˈpruːvl", 2, 1), ("honeymoon", "ˈhʌnimuːn", 1, 3), ("repeat", "rɪˈpiːt", 2, 1),
                    ("tomato", "təˈmɑːtəʊ", 2, 1), ("foundation", "faʊnˈdeɪʃn", 2, 1), ("historical", "hɪˈstɒrɪkl", 2, 1), ("piano", "piˈænəʊ", 2, 1),
                    ("disappointed", "ˌdɪsəˈpɔɪntɪd", 3, 1), ("decade", "ˈdekeɪd", 1, 2), ("decayed", "dɪˈkeɪd", 2, 1), ("attic", "ˈætɪk", 1, 2),
                    ("attack", "əˈtæk", 2, 1), ("despite", "dɪˈspaɪt", 2, 1), ("secret", "ˈsiːkrət", 1, 2), ("severe", "sɪˈvɪə", 2, 1)]:
    stress(u, w, tr, k, x)
F(u, "VDC", "'desert' (a dry, sandy place) is stressed on the {first|second} syllable, unlike 'dessert'.", "desert /ˈdezət/ – dessert /dɪˈzɜːt/.")
F(u, "VDC", "'a rebel' is stressed on the {first|second} syllable, while 'to rebel' is stressed on the second.", "rebel (n) /ˈrebl/ – rebel (v) /rɪˈbel/.")
F(u, "VDC", "'personnel' (employees) is stressed on the {last|first} syllable, unlike 'personal'.", "personal /ˈpɜːsənl/ – personnel /ˌpɜːsəˈnel/.")
F(u, "VDC", "'nationality' has primary stress on the {third|first} syllable.", "na-tion-AL-i-ty /ˌnæʃəˈnæləti/.")
F(u, "VDC", "'Saturday' is the only day of the week with {three|two} syllables.", "Saturday /ˈsætədeɪ/ – 3 âm tiết; các ngày khác 2 âm tiết.")
F(u, "VDC", "'W' is the only letter of the alphabet with {more than one|exactly one} syllable.", "W /ˈdʌbljuː/ có 3 âm tiết.")
F(u, "VDC", "{March, May and June|April, May and June} are the months with only one syllable.", "March, May, June – mỗi tháng 1 âm tiết; April có 2.")
F(u, "VDC", "In 'They were badly beaten / bitten', the first vowels of 'beaten' and 'bitten' are {/iː/ and /ɪ/|/ɪ/ and /iː/}.", "beaten /ˈbiːtn/ – bitten /ˈbɪtn/.")
F(u, "VDC", "In 'bedclothes' vs 'bad clothes', the contrast is between {/e/ and /æ/|/ɪ/ and /e/}.", "bed /bed/ – bad /bæd/.")
F(u, "VDC", "'Did you sleep? – Yes! On that ice.' The answer shows the speaker actually heard {'slip'|'sleep'}.", "Trượt trên băng → slip /slɪp/ (nguyên âm ngắn).")
F(u, "VDC", "In 'thirteen' said alone, the {second|first} syllable carries primary stress.", "thirteen /ˌθɜːˈtiːn/ – nhấn âm tiết sau; thirty /ˈθɜːti/ nhấn âm tiết đầu.")

# =====================================================================
u = unit(3, "Unit 3: Vowel Sounds 2, Word Stress", "Nguyên âm sau /uː/, /ʊ/, /ɑː/, /ɒ/, /ɔː/ · Trọng âm từ")
F(u, "NB", "Back vowels are produced by moving the tongue toward the {back|front} of the mouth.", "Nguyên âm sau: lưỡi lùi về phía sau, môi ít nhiều tròn.")
F(u, "NB", "/uː/ is a {long|short} vowel.", "/uː/ là nguyên âm dài.")
F(u, "NB", "For /uː/, the lips are {rounded tightly|spread wide}.", "Tròn môi chặt, lưỡi lên cao và lùi sau.")
F(u, "NB", "For /ʊ/, the lips are {less rounded than|more rounded than} for /uː/.", "/ʊ/: môi ít tròn hơn /uː/, âm ngắn.")
F(u, "NB", "/ʊ/ is a {short|long} vowel.", "/ʊ/ là nguyên âm ngắn.")
F(u, "NB", "For /ɑː/, the lips are {unrounded|rounded}.", "/ɑː/: miệng mở rộng, môi không tròn, lưỡi thấp và lùi sau.")
F(u, "NB", "For /ɔː/, the lips are {rounded|spread}.", "/ɔː/: môi tròn, âm dài.")
F(u, "NB", "/ɒ/ is a {short|long} vowel.", "/ɒ/ là nguyên âm ngắn, miệng mở và thả lỏng.")
F(u, "NB", "For /ɑː/, the jaw is lowered {more|less} than for other back vowels.", "Hàm hạ thấp nhất khi phát âm /ɑː/.")
F(u, "NB", "About {90%|50%} of two-syllable nouns have first-syllable stress.", "Khoảng 90% danh từ 2 âm tiết nhấn âm tiết đầu (problem, freedom).")
F(u, "NB", "Most two-syllable names such as David and Sarah have {first|second}-syllable stress.", "Tên riêng 2 âm tiết thường nhấn âm tiết đầu.")
F(u, "NB", "In two-syllable noun–verb pairs, the noun is stressed on the {first|second} syllable.", "Danh từ nhấn âm tiết 1, động từ nhấn âm tiết 2 (record, present, conduct).")
F(u, "NB", "With -graphy and -logy, stress falls on the syllable {immediately before|immediately after} the suffix.", "Ví dụ: geOgraphy, biOlogy.")
F(u, "NB", "With French suffixes such as -ee, -eer, -ese, stress falls on {the suffix itself|the first syllable}.", "volunTEER, enginEER, JapanESE.")
F(u, "NB", "With suffixes beginning with -i (-ic, -ion, -ity, -ian), stress the syllable {immediately before|immediately after} the suffix.", "strateGIC → stra-TE-gic; muSIcian.")
F(u, "TH", "Many Americans from the West and Midwest pronounce 'bought' with {/ɑː/|/ʊ/}.", "Nhiều người Mỹ không dùng /ɔː/ mà thay bằng /ɑː/.")
F(u, "TH", "If word stress is wrong, a listener {may not understand|will always understand} you even if all sounds are correct.", "Trọng âm sai có thể gây hiểu nhầm.")
F(u, "TH", "Stressing the wrong syllable in 'I like history' may sound like 'I like {his story|his tree}'.", "Ví dụ trong giáo trình.")
F(u, "TH", "Saying 'We have tutors' with equal stress may sound like 'We have {two tours|two doors}'.", "Ví dụ trong giáo trình.")
F(u, "TH", "If the second noun is made of the first (e.g. 'wool coat'), primary stress goes on the {second|first} noun.", "Quy tắc 2: chất liệu + vật → nhấn cả hai, trọng âm chính ở danh từ thứ hai.")
F(u, "TH", "Not all pairs shift stress: 'report' (n) and 'report' (v) are {stressed the same way|stressed differently}.", "a report / to report đều nhấn âm tiết 2.")
F(u, "TH", "'answer' as a noun and as a verb is stressed {the same way|differently}.", "an answer / to answer đều nhấn âm tiết 1.")
F(u, "TH", "'politics' is an exception to the -ic rule because it is stressed on the {first|second} syllable.", "POlitics /ˈpɒlətɪks/ – ngoại lệ.")
F(u, "TH", "'coffee' is an exception to the -ee rule: it is stressed on the {first|last} syllable.", "COffee /ˈkɒfi/ – ngoại lệ của đuôi -ee.")
F(u, "TH", "'television' is an exception to the -ion rule: in British English it is stressed on the {first|third} syllable.", "/ˈtelɪvɪʒn/ – ngoại lệ.")
F(u, "TH", "Word stress helps listeners {recognise words in connected speech|spell words}.", "Mẫu trọng âm giúp người nghe nhận ra từ trong lời nói liền mạch.")
for w, tr, r, x in [("pool", "puːl", "uː", "ʊ"), ("pull", "pʊl", "ʊ", "uː"), ("fool", "fuːl", "uː", "ʊ"), ("full", "fʊl", "ʊ", "uː"),
                    ("Luke", "luːk", "uː", "ʊ"), ("look", "lʊk", "ʊ", "uː"), ("foot", "fʊt", "ʊ", "uː"), ("food", "fuːd", "uː", "ʊ"),
                    ("cook", "kʊk", "ʊ", "uː"), ("true", "truː", "uː", "ʊ"), ("put", "pʊt", "ʊ", "ʌ"), ("would", "wʊd", "ʊ", "uː"),
                    ("far", "fɑː", "ɑː", "ɔː"), ("four", "fɔː", "ɔː", "ɑː"), ("card", "kɑːd", "ɑː", "ɔː"), ("cord", "kɔːd", "ɔː", "ɑː"),
                    ("clock", "klɒk", "ɒ", "ɔː"), ("want", "wɒnt", "ɒ", "æ"), ("water", "ˈwɔːtə", "ɔː", "ɒ"), ("thought", "θɔːt", "ɔː", "əʊ"),
                    ("wrong", "rɒŋ", "ɒ", "ɔː"), ("saw", "sɔː", "ɔː", "ɑː"), ("short", "ʃɔːt", "ɔː", "ɒ"), ("shot", "ʃɒt", "ɒ", "ɔː"),
                    ("knowledge", "ˈnɒlɪdʒ", "ɒ", "əʊ"), ("walk", "wɔːk", "ɔː", "ɒ"), ("heart", "hɑːt", "ɑː", "ɜː")]:
    vowel(u, w, tr, r, x, which="vowel sound" if w not in ("water", "knowledge") else "stressed vowel")
for w, tr, k, x in [("application", "ˌæplɪˈkeɪʃn", 3, 1), ("motivation", "ˌməʊtɪˈveɪʃn", 3, 1), ("curiosity", "ˌkjʊəriˈɒsəti", 3, 1),
                    ("possibility", "ˌpɒsəˈbɪləti", 3, 1), ("strategic", "strəˈtiːdʒɪk", 2, 1), ("specific", "spəˈsɪfɪk", 2, 1),
                    ("electric", "ɪˈlektrɪk", 2, 1), ("volunteer", "ˌvɒlənˈtɪə", 3, 1), ("engineer", "ˌendʒɪˈnɪə", 3, 1),
                    ("career", "kəˈrɪə", 2, 1), ("economy", "ɪˈkɒnəmi", 2, 1), ("economics", "ˌiːkəˈnɒmɪks", 3, 2),
                    ("photography", "fəˈtɒɡrəfi", 2, 1), ("photographic", "ˌfəʊtəˈɡræfɪk", 3, 1), ("musician", "mjuˈzɪʃn", 2, 1),
                    ("geography", "dʒiˈɒɡrəfi", 2, 1), ("mechanic", "məˈkænɪk", 2, 1), ("electrician", "ɪˌlekˈtrɪʃn", 3, 2),
                    ("authority", "ɔːˈθɒrəti", 2, 1), ("automatic", "ˌɔːtəˈmætɪk", 3, 1), ("humidity", "hjuːˈmɪdəti", 2, 3),
                    ("energetic", "ˌenəˈdʒetɪk", 3, 1), ("biology", "baɪˈɒlədʒi", 2, 1), ("creativity", "ˌkriːeɪˈtɪvəti", 3, 2),
                    ("chemical", "ˈkemɪkl", 1, 2), ("diplomatic", "ˌdɪpləˈmætɪk", 3, 1), ("employee", "ɪmˌplɔɪˈiː", 3, 2)]:
    stress(u, w, tr, k, x)
F(u, "VDC", "In 'She presented the award', 'present' is stressed on the {second|first} syllable.", "Động từ present /prɪˈzent/ nhấn âm tiết 2.")
F(u, "VDC", "In 'He broke a record', 'record' is stressed on the {first|second} syllable.", "Danh từ record /ˈrekɔːd/ nhấn âm tiết 1.")
F(u, "VDC", "In 'He conducts the orchestra', 'conduct' is stressed on the {second|first} syllable.", "Động từ conduct /kənˈdʌkt/.")
F(u, "VDC", "'photograph', 'photography' and 'photographic' are stressed on the {1st, 2nd and 3rd|1st, 1st and 3rd} syllables.", "PHOtograph – phoTOgraphy – photoGRAphic.")
F(u, "VDC", "'economy' and 'economics' have primary stress on {different|the same} syllables.", "eCOnomy – ecoNOmics.")
F(u, "VDC", "In 'apple pie', primary stress falls on {'pie'|'apple'}.", "Món làm từ táo → quy tắc chất liệu: trọng âm chính ở danh từ sau.")
F(u, "VDC", "In 'a school bus', primary stress falls on {'school'|'bus'}.", "Danh từ ghép thông thường: nhấn danh từ đầu.")
F(u, "VDC", "In 'paper towels', primary stress falls on {'towels'|'paper'}.", "Khăn làm bằng giấy → trọng âm chính ở danh từ sau.")
F(u, "VDC", "'Japanese' has primary stress on {the last|the first} syllable.", "Đuôi tiếng Pháp -ese: ˌdʒæpəˈniːz.")
F(u, "VDC", "'music' and 'musical' are both stressed on the {first|second} syllable, but 'musician' is not.", "MUsic – MUsical – muSIcian.")
F(u, "VDC", "'spots' and 'sports' have the vowels {/ɒ/ and /ɔː/|/ɔː/ and /ɒ/} respectively.", "spots /spɒts/ – sports /spɔːts/.")
F(u, "VDC", "'food for thought' contains /uː/ in 'food' and {/ɔː/|/ɒ/} in 'thought'.", "food /fuːd/, thought /θɔːt/.")
F(u, "VDC", "'fifteen' said alone is stressed on the {second|first} syllable, unlike 'fifty'.", "fifTEEN /ˌfɪfˈtiːn/ – FIFty /ˈfɪfti/.")

# =====================================================================
u = unit(4, "Unit 4: Vowel Sounds 3, Strong and Weak Forms", "Nguyên âm giữa /ɜː/, /ə/, /ʌ/ · Dạng mạnh và dạng yếu")
F(u, "NB", "Central vowels are produced with the tongue in the {centre|front} of the mouth.", "Nguyên âm giữa: lưỡi ở giữa khoang miệng.")
F(u, "NB", "For central vowels, the lips are {neutral|tightly rounded}.", "Môi trung tính, không dàn, không tròn.")
F(u, "NB", "/ɜː/ (written /əː/ in the book) is a {long|short} vowel.", "/ɜː/ = /əː/ là nguyên âm dài.")
F(u, "NB", "/ə/ is made like /ɜː/ but {very short|much longer}.", "/ə/ là âm rất ngắn.")
F(u, "NB", "/ʌ/ is a short, {relaxed|tense} sound.", "/ʌ/ ngắn và thả lỏng.")
F(u, "NB", "To make /ʌ/, start from /æ/ and {close|open} your mouth a little.", "Từ /æ/ khép miệng lại một chút → /ʌ/.")
F(u, "NB", "The tongue and jaw are {higher|lower} for /ɜː/ and /ə/ than for /ʌ/.", "/ʌ/ thấp hơn /ɜː/ và /ə/.")
F(u, "NB", "Function words include articles, conjunctions, prepositions, pronouns and {auxiliary verbs|main verbs}.", "Động từ chính là từ nội dung, không phải hư từ.")
F(u, "NB", "The weak form of 'and' is {/ən/ or /n/|/ænd/}.", "and: mạnh /ænd/ – yếu /ən/, /n/.")
F(u, "NB", "The strong form of 'the' is {/ðiː/|/ðə/}.", "the: mạnh /ðiː/ – yếu /ðə/.")
F(u, "NB", "The weak form of 'can' is {/kən/|/kæn/}.", "can: mạnh /kæn/ – yếu /kən/, /kn/.")
F(u, "NB", "The weak form of 'of' is {/əv/|/ɒv/}.", "of: mạnh /ɒv/ – yếu /əv/, /ə/.")
F(u, "NB", "The weak form of 'for' is {/fə/|/fɔː/}.", "for: mạnh /fɔː/ – yếu /fə/.")
F(u, "NB", "The strong form of 'a' is {/eɪ/|/æ/}.", "a: mạnh /eɪ/ – yếu /ə/.")
F(u, "NB", "The weak form of 'at' is {/ət/|/æt/}.", "at: mạnh /æt/ – yếu /ət/.")
F(u, "NB", "The weak form of 'but' is {/bət/|/bʊt/}.", "but: mạnh /bʌt/ – yếu /bət/.")
F(u, "TH", "Function words are usually {unstressed|stressed} and use the schwa /ə/.", "Hư từ thường không nhấn, dùng âm /ə/.")
F(u, "TH", "Weak forms are {quieter and quicker|louder and slower} than strong forms.", "Dạng yếu: nhỏ hơn, nhanh hơn, nguyên âm rất ngắn.")
F(u, "TH", "Function words take their strong form when they {are emphasised or contrasted|follow an article}.", "Nhấn mạnh hoặc tương phản → dạng mạnh.")
F(u, "TH", "Function words at the end of a sentence or question usually take their {strong|weak} form.", "Cuối câu → dạng mạnh: 'Yes, he was.'")
F(u, "TH", "Function words {have little meaning but a grammatical function|carry the main information}.", "Hư từ mang chức năng ngữ pháp, ít nghĩa.")
F(u, "TH", "Words like 'love', 'money' and 'son' are spelled with 'o' but pronounced with {/ʌ/|/ɒ/}.", "love /lʌv/, money /ˈmʌni/, son /sʌn/.")
F(u, "TH", "'cup' and 'cap' differ in the vowels {/ʌ/ and /æ/|/ɑː/ and /æ/}.", "cup /kʌp/ – cap /kæp/.")
F(u, "TH", "'bird', 'first' and 'learn' all contain the vowel {/ɜː/|/ʌ/}.", "bird /bɜːd/, first /fɜːst/, learn /lɜːn/.")
F(u, "TH", "The schwa /ə/ appears in {unstressed|stressed} syllables, whatever the spelling.", "Âm tiết không nhấn → /ə/ bất kể chữ viết.")
for w, tr, r, x in [("bird", "bɜːd", "ɜː", "ʌ"), ("nurse", "nɜːs", "ɜː", "ʊə"), ("work", "wɜːk", "ɜː", "ɔː"), ("word", "wɜːd", "ɜː", "ɔː"),
                    ("heard", "hɜːd", "ɜː", "ɪə"), ("shirt", "ʃɜːt", "ɜː", "ʌ"), ("world", "wɜːld", "ɜː", "ɔː"),
                    ("cup", "kʌp", "ʌ", "æ"), ("bug", "bʌɡ", "ʌ", "æ"), ("uncle", "ˈʌŋkl", "ʌ", "æ"), ("money", "ˈmʌni", "ʌ", "ɒ"),
                    ("son", "sʌn", "ʌ", "ɒ"), ("young", "jʌŋ", "ʌ", "ɒ"), ("country", "ˈkʌntri", "ʌ", "aʊ"), ("does", "dʌz", "ʌ", "uː"),
                    ("once", "wʌns", "ʌ", "ɒ"), ("blood", "blʌd", "ʌ", "uː"), ("enough", "ɪˈnʌf", "ʌ", "aʊ"), ("cousin", "ˈkʌzn", "ʌ", "aʊ")]:
    vowel(u, w, tr, r, x, which="stressed vowel" if "ˈ" in tr else "vowel sound")
for w, tr, r, x in [("about", "əˈbaʊt", "ə", "æ"), ("banana", "bəˈnɑːnə", "ə", "æ"), ("tomato", "təˈmɑːtəʊ", "ə", "əʊ"), ("support", "səˈpɔːt", "ə", "ʌ"),
                    ("concern", "kənˈsɜːn", "ə", "ɒ")]:
    F(u, "VD", "The first (unstressed) vowel in '%s' is {/%s/|/%s/}." % (w, r, x), "%s /%s/ – âm tiết đầu không nhấn → /ə/." % (w, tr))
F(u, "VD", "In 'Yes, he was.', 'was' is pronounced {/wɒz/|/wəz/}.", "Cuối câu → dạng mạnh /wɒz/.")
F(u, "VD", "In 'Yes, she does.', 'does' is pronounced {/dʌz/|/dəz/}.", "Cuối câu → dạng mạnh /dʌz/.")
F(u, "VD", "In 'I'd like to have a cup of coffee', 'to' is pronounced {/tə/|/tuː/}.", "Giữa câu, không nhấn → /tə/.")
F(u, "VD", "In 'I'll wait for the bus', 'for' is pronounced {/fə/|/fɔː/}.", "Giữa câu, không nhấn → /fə/.")
F(u, "VD", "In 'They can wait', 'can' is pronounced {/kən/|/kæn/}.", "/ðeɪ kən weɪt/ – dạng yếu.")
F(u, "VDC", "In 'What are you waiting for?', 'for' is pronounced {/fɔː/|/fə/}.", "Giới từ cuối câu hỏi → dạng mạnh.")
F(u, "VDC", "In '...but some are not', 'some' is pronounced {/sʌm/|/səm/} because of contrast.", "Tương phản → dạng mạnh.")
F(u, "VDC", "In 'Would you like some tea?', 'some' is pronounced {/səm/|/sʌm/}.", "Không nhấn → dạng yếu /səm/.")
F(u, "VDC", "In 'Where's he coming from?', 'from' is {strong /frɒm/|weak /frəm/}.", "Cuối câu → dạng mạnh.")
F(u, "VDC", "In 'Results differed from one region to another', 'from' is {weak /frəm/|strong /frɒm/}.", "Giữa câu, không nhấn → dạng yếu.")
F(u, "VDC", "In 'Is that your pen or mine?', 'your' is {strong /jɔː/|weak /jə/}.", "Tương phản your – mine → dạng mạnh.")
F(u, "VDC", "In 'You should have told me', 'have' is pronounced {/əv/|/hæv/}.", "Trợ động từ không nhấn → /əv/.")
F(u, "VDC", "In 'Do you object to her conduct? – Yes, I do.', the final 'do' is {/duː/|/də/}.", "Cuối câu trả lời → dạng mạnh /duː/.")
F(u, "VDC", "In 'She's as quiet as a mouse', both 'as' are pronounced {/əz/|/æz/}.", "Không nhấn → dạng yếu /əz/.")
F(u, "VDC", "In 'a banana', {only one|every} syllable has a full vowel; the others are /ə/.", "/ə bəˈnɑːnə/ – chỉ 'na' nhấn có /ɑː/.")
F(u, "VDC", "'The woman dancer's fast' and 'The woman dances fast' differ in {/ə/ vs /ɪ/ before the final /z/|the stressed vowel}.", "dancer's /ˈdɑːnsəz/ – dances /ˈdɑːnsɪz/.")
F(u, "VDC", "In 'No, that's not true. We ARE doing something', 'are' takes its {strong|weak} form for emphasis.", "Nhấn mạnh → dạng mạnh /ɑː/.")

# =====================================================================
u = unit(5, "Unit 5: Diphthongs, Linking Vowel Sounds", "8 nguyên âm đôi · Nối nguyên âm bằng /j/ và /w/")
F(u, "NB", "There are {8|6} diphthongs in English.", "8 nguyên âm đôi: /eɪ, aɪ, ɔɪ, ɪə, eə, ʊə, əʊ, aʊ/.")
F(u, "NB", "A diphthong can be thought of as a combination of {two|three} vowels.", "Nguyên âm đôi = sự kết hợp của hai nguyên âm.")
F(u, "NB", "Diphthongs are written with {two symbols|one symbol}.", "Mỗi phần của nguyên âm đôi có một ký hiệu.")
F(u, "NB", "/eɪ/, /aɪ/ and /ɔɪ/ all end in {/ɪ/|/ə/}.", "Nhóm kết thúc bằng /ɪ/.")
F(u, "NB", "/ɪə/, /eə/ and /ʊə/ all end in {/ə/|/ʊ/}.", "Nhóm kết thúc bằng /ə/.")
F(u, "NB", "/əʊ/ and /aʊ/ both end in {/ʊ/|/ɪ/}.", "Nhóm kết thúc bằng /ʊ/.")
F(u, "NB", "In a diphthong, the second part of the sound is {shorter|longer}.", "Phần thứ hai ngắn hơn phần đầu.")
F(u, "NB", "To make /aɪ/, start from the long sound {/ɑː/|/æ/} and move to /ɪ/.", "Giáo trình: /ɑː/ + /ɪ/ = /aɪ/.")
F(u, "NB", "To make /aʊ/, start from {/æ/|/ɒ/} and move to /ʊ/.", "Giáo trình: /æ/ + /ʊ/ = /aʊ/.")
F(u, "NB", "To make /ɔɪ/, start from {/ɔː/|/əʊ/} and move to /ɪ/.", "/ɔː/ + /ɪ/ = /ɔɪ/.")
F(u, "NB", "To make /əʊ/, start from {/ɜː/ (/əː/)|/ɔː/} and move to /ʊ/.", "/əː/ + /ʊ/ = /əʊ/.")
F(u, "NB", "A linking /j/ is added after words ending in /iː/, /eɪ/ or {/aɪ/|/aʊ/} before a vowel.", "say /j/ it, my /j/ answer.")
F(u, "NB", "A linking /w/ is added after words ending in /uː/, /əʊ/ or {/aʊ/|/aɪ/} before a vowel.", "go /w/ out, how /w/ are.")
F(u, "NB", "In modern British English, /ʊə/ in 'tour' is often simplified to {/ɔː/|/aʊ/}.", "tour → /tɔː/.")
F(u, "TH", "With a pure vowel the tongue {does not move|moves}, but with a diphthong it moves.", "Nguyên âm đơn: lưỡi đứng yên; nguyên âm đôi: lưỡi trượt.")
F(u, "TH", "Linking sounds /j/ and /w/ make English sound {more natural|more formal}.", "Âm nối giúp nói tự nhiên, trôi chảy hơn.")
F(u, "TH", "A linking /j/ or /w/ appears only when the next word begins with {a vowel|a consonant}.", "Nối nguyên âm – nguyên âm.")
F(u, "TH", "In American English, /ʊə/ is {rare|very common}.", "Thường đọc thành /ʊ/ hoặc /ɔː/, ví dụ poor /pʊr/.")
F(u, "TH", "'beer' and 'bear' differ in the diphthongs {/ɪə/ and /eə/|/eə/ and /ʊə/}.", "beer /bɪə/ – bear /beə/.")
F(u, "TH", "'pain', 'height' and 'boy' illustrate the three diphthongs ending in {/ɪ/|/ʊ/}.", "/eɪ/, /aɪ/, /ɔɪ/.")
F(u, "TH", "'shout' and 'sew' contrast {/aʊ/ and /əʊ/|/aɪ/ and /eɪ/}.", "shout /ʃaʊt/ – sew /səʊ/.")
F(u, "TH", "'cheers' and 'chairs' contrast {/ɪə/ and /eə/|/iː/ and /e/}.", "cheers /tʃɪəz/ – chairs /tʃeəz/.")
F(u, "TH", "In 'go out', the extra /w/ {links the two words smoothly|separates the two words}.", "Âm nối tạo cầu nối tự nhiên giữa hai từ.")
F(u, "TH", "Each diphthong moves {from the first vowel towards the second|from the second vowel to the first}.", "Lưỡi trượt từ nguyên âm thứ nhất sang thứ hai.")
for w, tr, r, x in [("day", "deɪ", "eɪ", "aɪ"), ("train", "treɪn", "eɪ", "e"), ("buy", "baɪ", "aɪ", "eɪ"), ("height", "haɪt", "aɪ", "eɪ"),
                    ("noise", "nɔɪz", "ɔɪ", "aɪ"), ("enjoy", "ɪnˈdʒɔɪ", "ɔɪ", "əʊ"), ("clear", "klɪə", "ɪə", "eə"), ("here", "hɪə", "ɪə", "eə"),
                    ("there", "ðeə", "eə", "ɪə"), ("repair", "rɪˈpeə", "eə", "ɪə"), ("only", "ˈəʊnli", "əʊ", "ɒ"), ("home", "həʊm", "əʊ", "aʊ"),
                    ("brown", "braʊn", "aʊ", "əʊ"), ("house", "haʊs", "aʊ", "əʊ"), ("poor", "pʊə", "ʊə", "ɔɪ"), ("sure", "ʃʊə", "ʊə", "ɜː"),
                    ("coat", "kəʊt", "əʊ", "ɔː"), ("hour", "ˈaʊə", "aʊ", "əʊ"), ("bowl", "bəʊl", "əʊ", "aʊ"), ("pear", "peə", "eə", "ɪə"),
                    ("beard", "bɪəd", "ɪə", "eə"), ("tourist", "ˈtʊərɪst", "ʊə", "aʊ"), ("way", "weɪ", "eɪ", "aɪ"), ("point", "pɔɪnt", "ɔɪ", "əʊ")]:
    vowel(u, w, tr, r, x, which="stressed vowel sound" if "ˈ" in tr else "vowel sound")
for ph, r in [("she is", "j"), ("say it", "j"), ("my answer", "j"), ("go out", "w"), ("do it", "w"), ("how are", "w"), ("see it", "j"),
              ("stay inside", "j"), ("throw it", "w"), ("no answer", "w"), ("go ahead", "w"), ("May I", "j"), ("I always", "j"),
              ("two eggs", "w"), ("blue eyes", "w"), ("tea is", "j"), ("you are", "w"), ("too old", "w"), ("free entry", "j"), ("buy it", "j")]:
    link(u, ph, r)
F(u, "VDC", "In 'I ate salmon for dinner', a linking {/j/|/w/} joins 'I' and 'ate'.", "I /aɪ/ tận cùng /ɪ/ → /j/.")
F(u, "VDC", "In 'Do you eat a balanced diet?', a linking {/w/|/j/} joins 'you' and 'eat'.", "you /juː/ tận cùng /uː/ → /w/.")
F(u, "VDC", "In 'Tuesday is fine', a linking {/j/|/w/} joins 'Tuesday' and 'is'.", "Tuesday tận cùng /eɪ/ (hoặc /i/) → /j/.")
F(u, "VDC", "In 'Joe isn't home', a linking /w/ comes between {'Joe' and 'isn't'|'isn't' and 'home'}.", "Joe /dʒəʊ/ + isn't → /w/; 'home' bắt đầu bằng phụ âm.")
F(u, "VDC", "In 'Is the window open?', a /w/ links {'window' and 'open'|'the' and 'window'}.", "window /ˈwɪndəʊ/ + open.")
F(u, "VDC", "In 'Is there snow on the ground?', 'snow' and 'on' are linked with {/w/|/j/}.", "snow /snəʊ/ + on → /w/.")
F(u, "VDC", "In 'the office', 'the' is pronounced {/ðiː/ and linked with /j/|/ðə/ and linked with /w/}.", "Trước nguyên âm: /ðiː/ + /j/.")
F(u, "VDC", "In 'Sure, go ahead', the linking sound between 'go' and 'ahead' is {/w/|/j/}.", "go /ɡəʊ/ tận cùng /ʊ/ → /w/.")
F(u, "VDC", "'nowhere' /ˈnəʊweə/ contains the diphthongs {/əʊ/ and /eə/|/aʊ/ and /ɪə/}.", "no-where.")
F(u, "VDC", "'poison' is transcribed {/ˈpɔɪzən/|/ˈpəʊzən/}.", "poison có /ɔɪ/.")
F(u, "VDC", "'Europe' is transcribed {/ˈjʊərəp/|/ˈjaʊrəp/}.", "Europe /ˈjʊərəp/.")
F(u, "VDC", "In 'sky, bike, win, nice, time', the odd one out is {'win'|'nice'}.", "win /wɪn/; các từ còn lại có /aɪ/.")
F(u, "VDC", "In 'noise, enjoy, foil, hole, point', the odd one out is {'hole'|'foil'}.", "hole /həʊl/; các từ còn lại có /ɔɪ/.")
F(u, "VDC", "In 'found, throw, hour, crowd, around', the odd one out is {'throw'|'crowd'}.", "throw /θrəʊ/; các từ còn lại có /aʊ/.")
F(u, "VDC", "In 'destroy, spoil, annoy, join, going', the odd one out is {'going'|'spoil'}.", "going /ˈɡəʊɪŋ/; các từ còn lại có /ɔɪ/.")
F(u, "VDC", "In 'Do you know everyone here?', a /w/ link occurs between {'know' and 'everyone'|'everyone' and 'here'}.", "know /nəʊ/ + everyone → /w/.")

# =====================================================================
u = unit(6, "Unit 6: Consonants 1, Linking Consonant Sounds", "Âm tắc /p, b, t, d, k, ɡ/ · Nối phụ âm · /t/ đọc lướt (flap)")
F(u, "NB", "Plosive consonants are also called {stop|glide} consonants.", "Plosive = stop consonant (âm tắc/bật).")
F(u, "NB", "There are {six|eight} English plosive consonant sounds.", "/p, b, t, d, k, ɡ/.")
F(u, "NB", "Plosives are made by stopping the air stream and then {releasing it suddenly|letting it out through the nose}.", "Chặn luồng hơi rồi bật ra đột ngột.")
F(u, "NB", "/p/, /t/ and /k/ are {voiceless|voiced} sounds.", "Không dùng giọng (dây thanh không rung).")
F(u, "NB", "/b/, /d/ and /ɡ/ are {voiced|voiceless} sounds.", "Dùng giọng (dây thanh rung).")
F(u, "NB", "For /p/, you first close your {lips|teeth} hard.", "Mím chặt môi, đẩy hơi, rồi mở môi bật hơi.")
F(u, "NB", "For /t/, the tongue is first put {behind the top teeth|against the soft palate}.", "Đầu lưỡi đặt sau răng trên (chỗ lợi).")
F(u, "NB", "For /k/, the {back|tip} of the tongue touches the back of the roof of the mouth.", "Cuống lưỡi chạm phần sau vòm miệng.")
F(u, "NB", "To make /b/, practise /p/ and then {use your voice|blow out more air}.", "/b/ là cặp hữu thanh của /p/.")
F(u, "NB", "When linking two identical consonants, say the sound {once but hold it a little longer|twice}.", "class schedule → một /s/ kéo dài.")
F(u, "NB", "When a final consonant links to a vowel, the consonant seems to {move to the next word|disappear}.", "clean up → 'clea-nup'.")
F(u, "NB", "A flapped /t/ is pronounced like a {quick /d/|strong /tʃ/}.", "Ví dụ: a lot of, get off.")
F(u, "TH", "A final /t/ is flapped when it comes {after a vowel and before another vowel|between two consonants}.", "Điều kiện: nguyên âm + t + nguyên âm.")
F(u, "TH", "/b/, /d/ and /ɡ/ are sometimes quieter because the air {isn't released suddenly|goes through the nose}.", "Âm hữu thanh thường bật hơi yếu hơn.")
F(u, "TH", "Holding a tissue in front of your mouth shows a stronger puff of air for {/p/ than for /b/|/b/ than for /p/}.", "Âm vô thanh bật hơi mạnh hơn.")
F(u, "TH", "'pills' and 'bills' differ only in {voicing|place of articulation}.", "/p/ và /b/ cùng vị trí (hai môi), khác hữu thanh/vô thanh.")
F(u, "TH", "/t/ and /k/ differ in {place of articulation|voicing}.", "Cả hai vô thanh; /t/ ở lợi, /k/ ở ngạc mềm.")
F(u, "TH", "/d/ and /ɡ/ are both voiced but differ in {place of articulation|manner of articulation}.", "/d/ lợi – /ɡ/ ngạc mềm; cả hai đều là âm tắc.")
F(u, "TH", "'beautiful eyes' linked sounds like {'beautifu-lies'|'beautiful-leyes' with a pause}.", "Phụ âm cuối chuyển sang từ sau.")
F(u, "TH", "Linking consonants in connected speech makes speech {smoother|more separated}.", "Nối âm giúp nói liền mạch.")
F(u, "TH", "Mixing up /k/ and /ɡ/ can change 'cold' into {'gold'|'code'}.", "cold /kəʊld/ – gold /ɡəʊld/.")
F(u, "TH", "Mixing up /t/ and /d/ can change 'time' into {'dime'|'tame'}.", "time /taɪm/ – dime /daɪm/.")
for w, tr, r, x in [("cap", "kæp", "voiceless", "voiced"), ("cab", "kæb", "voiced", "voiceless"), ("rope", "rəʊp", "voiceless", "voiced"),
                    ("robe", "rəʊb", "voiced", "voiceless"), ("cart", "kɑːt", "voiceless", "voiced"), ("card", "kɑːd", "voiced", "voiceless"),
                    ("back", "bæk", "voiceless", "voiced"), ("bag", "bæɡ", "voiced", "voiceless"), ("write", "raɪt", "voiceless", "voiced"),
                    ("ride", "raɪd", "voiced", "voiceless"), ("clock", "klɒk", "voiceless", "voiced"), ("clog", "klɒɡ", "voiced", "voiceless")]:
    F(u, "VD", "The final consonant in '%s' is {%s|%s}." % (w, r, x), "%s /%s/ – âm cuối %s." % (w, tr, "vô thanh" if r == "voiceless" else "hữu thanh"))
for w, tr, r, x in [("path", "pɑːθ", "p", "b"), ("bath", "bɑːθ", "b", "p"), ("goat", "ɡəʊt", "ɡ", "k"), ("curl", "kɜːl", "k", "ɡ"),
                    ("girl", "ɡɜːl", "ɡ", "k"), ("dry", "draɪ", "d", "t"), ("tore", "tɔː", "t", "d"), ("glass", "ɡlɑːs", "ɡ", "k")]:
    F(u, "VD", "'%s' begins with the sound {/%s/|/%s/}." % (w, r, x), "%s /%s/." % (w, tr))
for ph, ok, bad, x in [("a lot of", "flapped /t/", "silent /t/", "a lot of → /t/ giữa hai nguyên âm đọc như /d/ nhanh."),
                       ("get off", "flapped /t/", "aspirated /tʰ/", "get off → 'ge-doff'."),
                       ("class schedule", "one long /s/", "two separate /s/ sounds", "Hai phụ âm giống nhau → đọc một lần, kéo dài."),
                       ("we'll look", "one long /l/", "two separate /l/ sounds", "/wiːl lʊk/ → /wiːlʊk/."),
                       ("take control", "one long /k/", "two released /k/ sounds", "Hai /k/ → một /k/ giữ lâu hơn."),
                       ("clean up", "'clea-nup'", "'clean-pup'", "/n/ chuyển sang nguyên âm sau."),
                       ("job offer", "'jo-boffer'", "'job-loffer'", "/b/ nối sang nguyên âm sau.")]:
    F(u, "VD", "'%s' is normally linked with {%s|%s}." % (ph, ok, bad), x)
F(u, "VDC", "In 'Laila got over her cold', the /t/ in 'got over' is {flapped|silent}.", "got over: /t/ giữa hai nguyên âm → flap (như /d/ nhanh).")
F(u, "VDC", "In 'What color was the cab?', mishearing /b/ as /p/ would give {'cap'|'cat'}.", "cab /kæb/ – cap /kæp/.")
F(u, "VDC", "'Are there any seeds left?' – 'seeds' ends with {/dz/|/ts/}.", "seeds /siːdz/ – seats /siːts/.")
F(u, "VDC", "In 'stop pushing', the two /p/ sounds are {joined as one held /p/|separated by a vowel}.", "Hai phụ âm giống nhau ở ranh giới từ.")
F(u, "VDC", "In 'big girl', the /ɡ/ of 'big' is {held and joined to the /ɡ/ of 'girl'|released twice}.", "Hai /ɡ/ → một /ɡ/ kéo dài.")
F(u, "VDC", "'These bills are huge – we need to call the phone company' shows the word heard was {'bills'|'pills'}.", "Hoá đơn (bills) – công ty điện thoại.")
F(u, "VDC", "'I don't have any glue. – Will tape help?' shows the word heard was {'glue'|'clue'}.", "glue /ɡluː/ – keo dán.")
F(u, "VDC", "In 'Where did the time go? – It's already midnight.', the word heard was {'time'|'dime'}.", "time /taɪm/ – thời gian.")
F(u, "VDC", "In 'get it', the /t/ of 'get' is usually {flapped|doubled}.", "Nguyên âm + t + nguyên âm → flap.")
F(u, "VDC", "In 'Pooh! Boo! two do coo goo', the plosives in order are {/p, b, t, d, k, ɡ/|/b, p, d, t, ɡ, k/}.", "Theo thứ tự trong bảng giáo trình.")

# =====================================================================
u = unit(7, "Unit 7: Consonants 2, Sentence Stress and Rhythm", "Âm xát /s, z, ʃ, ʒ, f, v/ · Trọng âm câu và nhịp điệu")
F(u, "NB", "Fricatives are produced when air passes through a {small space|completely closed passage} and creates friction.", "Hơi đi qua khe hẹp tạo tiếng xát/rít.")
F(u, "NB", "/s/, /z/, /ʃ/, /ʒ/, /f/ and /v/ are {fricatives|plosives}.", "Sáu âm xát của Unit 7.")
F(u, "NB", "/θ/ and /ð/ are {dental|glottal} fricatives.", "Âm xát răng – học ở Unit 9.")
F(u, "NB", "/h/ is a {glottal|dental} fricative.", "Âm xát thanh hầu – học ở Unit 11.")
F(u, "NB", "/z/ is the {voiced|voiceless} partner of /s/.", "Phát /s/ rồi dùng giọng → /z/.")
F(u, "NB", "/ʒ/ is the voiced partner of {/ʃ/|/s/}.", "Phát /ʃ/ rồi dùng giọng → /ʒ/.")
F(u, "NB", "/v/ is the voiced partner of {/f/|/b/}.", "Phát /f/ rồi dùng giọng → /v/.")
F(u, "NB", "For /f/, you touch your top teeth with your {bottom lip|tongue}.", "Môi dưới chạm răng trên, thổi hơi.")
F(u, "NB", "For /ʃ/, you push your lips forward a little {into a circle|and spread them}.", "Môi hơi chu tròn ra trước.")
F(u, "NB", "For /s/, you {do not use|use} your voice.", "/s/ là âm vô thanh.")
F(u, "NB", "Nouns, main verbs, adjectives and adverbs are {content|structure} words.", "Từ nội dung (content words).")
F(u, "NB", "Negatives such as 'can't' and 'not' are {content|structure} words.", "Từ phủ định là từ nội dung → thường được nhấn.")
F(u, "NB", "Wh-words such as 'what' and 'how' are {content|structure} words.", "Từ để hỏi là từ nội dung.")
F(u, "NB", "Interjections such as 'yes' and 'wow' are {content|structure} words.", "Thán từ là từ nội dung.")
F(u, "NB", "Articles, prepositions, pronouns and auxiliary verbs are {structure|content} words.", "Từ cấu trúc (function words).")
F(u, "TH", "Sentence stress (prominence) is decided by {speaker choice|fixed grammar rules}.", "Trọng âm từ do quy tắc; trọng âm câu do người nói lựa chọn.")
F(u, "TH", "Word stress is generally decided by {language rules|speaker choice}.", "Trọng âm từ theo quy tắc ngôn ngữ.")
F(u, "TH", "Speakers usually stress content words because they {carry the information|carry the grammar}.", "Từ nội dung mang thông tin.")
F(u, "TH", "In languages such as French and Japanese, syllables have {more or less equal stress|strong and weak beats}.", "Ngôn ngữ nhịp âm tiết.")
F(u, "TH", "English, Arabic and German have {stressed and unstressed|equally stressed} words and syllables.", "Ngôn ngữ nhịp trọng âm.")
F(u, "TH", "Learners often transfer the rhythm of their {first language|textbook} into English.", "Chuyển di nhịp điệu tiếng mẹ đẻ một cách vô thức.")
F(u, "TH", "In English rhythm, the time between strong beats stays {about the same|longer when more syllables come between}.", "Âm tiết yếu được nói nhanh hơn để giữ nhịp.")
F(u, "TH", "Learning English rhythm improves {listening comprehension and speaking|only reading}.", "Theo giáo trình.")
F(u, "TH", "Hearing only the stressed content words usually makes a dialogue {easier|harder} to understand than hearing only function words.", "Từ nội dung chứa thông tin chính.")
F(u, "TH", "Function words are {not always|always} unstressed; the speaker may stress them.", "Giáo trình: 'although this is not always the case'.")
for w, l, tr, r, x in [("decision", "s", "dɪˈsɪʒn", "ʒ", "z"), ("Asia", "s", "ˈeɪʒə", "ʒ", "s"), ("should", "sh", "ʃʊd", "ʃ", "s"),
                       ("machines", "ch", "məˈʃiːnz", "ʃ", "tʃ"), ("Chicago", "ch", "ʃɪˈkɑːɡəʊ", "ʃ", "tʃ"), ("museum", "s", "mjuˈziːəm", "z", "s"),
                       ("business", "first s", "ˈbɪznəs", "z", "s"), ("office", "f", "ˈɒfɪs", "f", "v"), ("prize", "z", "praɪz", "z", "s"),
                       ("price", "c", "praɪs", "s", "z"), ("lazy", "z", "ˈleɪzi", "z", "s"), ("massage", "g", "ˈmæsɑːʒ", "ʒ", "dʒ"),
                       ("television", "s", "ˈtelɪvɪʒn", "ʒ", "ʃ"), ("sugar", "s", "ˈʃʊɡə", "ʃ", "s"), ("ocean", "c", "ˈəʊʃn", "ʃ", "s"),
                       ("leave", "v", "liːv", "v", "f"), ("enough", "gh", "ɪˈnʌf", "f", "v"), ("eyes", "s", "aɪz", "z", "s"),
                       ("measure", "s", "ˈmeʒə", "ʒ", "ʃ"), ("visit", "s", "ˈvɪzɪt", "z", "s")]:
    sound(u, w, l, tr, r, x)
for sent, wd, ok in [("She bought a new car.", "a", False), ("She bought a new car.", "car", True), ("I can't come today.", "can't", True),
                     ("What do you do to relax?", "what", True), ("It helps me relax.", "me", False), ("I close my eyes.", "eyes", True),
                     ("He's in the garden.", "in", False), ("The children are playing.", "playing", True), ("Wow, that's great!", "wow", True),
                     ("I think about the sun.", "about", False)]:
    F(u, "VD", "In '%s', '%s' is normally {%s|%s}." % (sent, wd, "stressed" if ok else "unstressed", "unstressed" if ok else "stressed"),
      "'%s' là %s → %s." % (wd, "từ nội dung" if ok else "từ cấu trúc", "thường được nhấn" if ok else "thường không nhấn"))
F(u, "VDC", "'He races horses' and 'He raises horses' contrast {/s/ and /z/|/ʃ/ and /ʒ/}.", "races /ˈreɪsɪz/ – raises /ˈreɪzɪz/.")
F(u, "VDC", "If /z/ is devoiced in 'She has blue eyes', it may sound like 'blue {ice|ace}'.", "eyes /aɪz/ → ice /aɪs/.")
F(u, "VDC", "In 'A quiet beach', the stressed words are {'quiet' and 'beach'|'a' and 'beach'}.", "Tính từ + danh từ là từ nội dung.")
F(u, "VDC", "In 'What do you think about?', the content words are {'what' and 'think'|'do' and 'you'}.", "Wh-word và động từ chính được nhấn.")
F(u, "VDC", "In 'I think about the warm sun on my face', the stressed words include {'think', 'warm', 'sun', 'face'|'the', 'on', 'my'}.", "Danh từ, tính từ, động từ chính.")
F(u, "VDC", "'Do you spell that with a C or a Z?' contrasts the letters' initial sounds {/s/ and /z/|/ʃ/ and /ʒ/}.", "C /siː/ – Z /zed/ (BrE).")
F(u, "VDC", "'Sip it slowly' vs 'Zip it slowly' differ in {voicing of the first sound|the vowel}.", "/s/ vô thanh – /z/ hữu thanh.")
F(u, "VDC", "In the TV show title 'What's the Occasion?', 'occasion' contains {/ʒ/|/ʃ/}.", "occasion /əˈkeɪʒn/.")
F(u, "VDC", "Tapping 'ONE and TWO and THREE' shows that English rhythm is {stress-timed|syllable-timed}.", "Nhịp dựa trên các âm tiết mạnh.")
F(u, "VDC", "In 'We fix copy machines', 'machines' has /ʃ/ and {/z/|/s/} at the end.", "machines /məˈʃiːnz/.")
F(u, "VDC", "'few', 'fast', 'five' begin with /f/ while 'view', 'voices', 'vegetables' begin with {/v/|/f/}.", "Phân biệt /f/ – /v/.")

# =====================================================================
u = unit(8, "Unit 8: Consonants 3, -S/-Es and -D/-Ed Endings", "Âm tắc xát /tʃ/, /dʒ/ · Cách đọc đuôi -s/-es và -d/-ed")
F(u, "NB", "Affricates are made of a {stop immediately followed by a fricative|fricative followed by a stop}.", "Ví dụ /tʃ/ = /t/ + /ʃ/.")
F(u, "NB", "There are {two|four} affricates in English.", "/tʃ/ và /dʒ/.")
F(u, "NB", "/tʃ/ is {voiceless|voiced}.", "Không dùng giọng.")
F(u, "NB", "/dʒ/ is the voiced partner of {/tʃ/|/ʃ/}.", "Phát /tʃ/ rồi dùng giọng → /dʒ/.")
F(u, "NB", "To make /tʃ/, begin /t/ and then move your tongue back as you say {/ʃ/|/s/}.", "Bắt đầu như /t/ rồi lùi lưỡi khi phát /ʃ/.")
F(u, "NB", "-s/-es is pronounced /ɪz/ after {/s, z, ʃ, ʒ, tʃ, dʒ/|/p, t, k, f, θ/}.", "Âm xuýt, âm rít → /ɪz/.")
F(u, "NB", "-s/-es is pronounced /s/ after voiceless consonants such as {/p, t, k, f, θ/|/b, d, ɡ, v, ð/}.", "Âm vô thanh → /s/.")
F(u, "NB", "-s/-es is pronounced /z/ after voiced consonants and {all vowels|voiceless consonants}.", "Âm hữu thanh và nguyên âm → /z/.")
F(u, "NB", "-ed is pronounced /ɪd/ after {/t/ and /d/|/p/ and /k/}.", "needed, wanted.")
F(u, "NB", "-ed is pronounced /t/ after voiceless sounds such as {/p, k, f, s, ʃ, tʃ/|/b, ɡ, v, z, dʒ/}.", "hopped, laughed, watched.")
F(u, "NB", "-ed is pronounced /d/ after voiced sounds and {all vowels|voiceless sounds}.", "loved, called, borrowed.")
F(u, "TH", "Most of the time, -s/-es and -d/-ed endings are {added consonant sounds|extra syllables}.", "Chỉ là phụ âm thêm vào, trừ /ɪz/, /ɪd/.")
F(u, "TH", "Saying 'kicked' as 'kick-ed' {adds an extra syllable|drops the ending}.", "kicked /kɪkt/ chỉ có 1 âm tiết.")
F(u, "TH", "Dropping -s/-es or -d/-ed endings in speech {can change the meaning|never changes the meaning}.", "Ví dụ: My tire's flat / My tires are flat.")
F(u, "TH", "The /ɪz/ and /ɪd/ endings {add a syllable|do not add a syllable}.", "crash-es, start-ed.")
F(u, "TH", "In a few adjectives like 'wicked' and 'naked', -ed is pronounced {/ɪd/|/t/}.", "Ngoại lệ tính từ: /ˈwɪkɪd/, /ˈneɪkɪd/.")
F(u, "TH", "Adding endings often creates {consonant clusters|extra vowels} at the end of words.", "Ví dụ /kt/ trong kicked.")
F(u, "TH", "The choice between /s/ and /z/ depends on the {final sound|final letter} of the word.", "Theo ÂM cuối, không theo chữ cái.")
F(u, "TH", "'cheap' and 'jeep' differ in {voicing|place of articulation} of the first sound.", "/tʃ/ vô thanh – /dʒ/ hữu thanh.")
F(u, "TH", "'cherry' and 'Jerry' are a minimal pair contrasting {/tʃ/ and /dʒ/|/ʃ/ and /ʒ/}.", "/ˈtʃeri/ – /ˈdʒeri/.")
for w, tr, r, x in [("needed", "ˈniːdɪd", "ɪd", "d"), ("wanted", "ˈwɒntɪd", "ɪd", "t"), ("hopped", "hɒpt", "t", "d"), ("thanked", "θæŋkt", "t", "ɪd"),
                    ("laughed", "lɑːft", "t", "d"), ("watched", "wɒtʃt", "t", "ɪd"), ("finished", "ˈfɪnɪʃt", "t", "ɪd"), ("divorced", "dɪˈvɔːst", "t", "d"),
                    ("robbed", "rɒbd", "d", "t"), ("loved", "lʌvd", "d", "ɪd"), ("breathed", "briːðd", "d", "t"), ("changed", "tʃeɪndʒd", "d", "ɪd"),
                    ("seemed", "siːmd", "d", "ɪd"), ("borrowed", "ˈbɒrəʊd", "d", "t"), ("called", "kɔːld", "d", "ɪd"), ("added", "ˈædɪd", "ɪd", "d"),
                    ("decided", "dɪˈsaɪdɪd", "ɪd", "d"), ("guessed", "ɡest", "t", "ɪd"), ("realized", "ˈriːəlaɪzd", "d", "t"), ("explained", "ɪkˈspleɪnd", "d", "ɪd"),
                    ("checked", "tʃekt", "t", "d"), ("counted", "ˈkaʊntɪd", "ɪd", "t"), ("massaged", "ˈmæsɑːʒd", "d", "t"), ("stopped", "stɒpt", "t", "ɪd")]:
    ed(u, w, tr, r, x)
for w, tr, r, x in [("buses", "ˈbʌsɪz", "ɪz", "s"), ("roses", "ˈrəʊzɪz", "ɪz", "z"), ("watches", "ˈwɒtʃɪz", "ɪz", "s"), ("bridges", "ˈbrɪdʒɪz", "ɪz", "z"),
                    ("cups", "kʌps", "s", "z"), ("books", "bʊks", "s", "ɪz"), ("laughs", "lɑːfs", "s", "z"), ("months", "mʌnθs", "s", "z"),
                    ("clubs", "klʌbz", "z", "s"), ("gloves", "ɡlʌvz", "z", "s"), ("songs", "sɒŋz", "z", "s"), ("boys", "bɔɪz", "z", "s"),
                    ("pages", "ˈpeɪdʒɪz", "ɪz", "s"), ("tickets", "ˈtɪkɪts", "s", "z"), ("grades", "ɡreɪdz", "z", "ɪz"), ("copies", "ˈkɒpiz", "z", "s"),
                    ("colleges", "ˈkɒlɪdʒɪz", "ɪz", "z"), ("headaches", "ˈhedeɪks", "s", "z"), ("explains", "ɪkˈspleɪnz", "z", "s"), ("garages", "ˈɡærɑːʒɪz", "ɪz", "z")]:
    es(u, w, tr, r, x)
for w, l, tr, r, x in [("furniture", "t", "ˈfɜːnɪtʃə", "tʃ", "t"), ("question", "t", "ˈkwestʃən", "tʃ", "ʃ"), ("soldier", "d", "ˈsəʊldʒə", "dʒ", "d"),
                       ("large", "g", "lɑːdʒ", "dʒ", "ʒ"), ("Dutch", "tch", "dʌtʃ", "tʃ", "ʃ"), ("orange", "g", "ˈɒrɪndʒ", "dʒ", "ɡ")]:
    sound(u, w, l, tr, r, x)
F(u, "VDC", "'learned' as an adjective (= scholarly) ends in {/ɪd/|/d/}, unlike the verb 'learned'.", "learned (adj) /ˈlɜːnɪd/.")
F(u, "VDC", "'blessed' as an adjective is pronounced {/ˈblesɪd/|/blest/}.", "Ngoại lệ tính từ đuôi -ed.")
F(u, "VDC", "'crooked' (not straight) is pronounced {/ˈkrʊkɪd/|/krʊkt/}.", "Ngoại lệ tính từ đuôi -ed.")
F(u, "VDC", "'aged' meaning 'very old' is pronounced {/ˈeɪdʒɪd/|/eɪdʒd/}.", "Tính từ aged /ˈeɪdʒɪd/.")
F(u, "VDC", "'married' /ˈmærid/: the -ed is {/d/|/ɪd/} because the verb ends in a vowel sound.", "marry tận cùng nguyên âm → /d/.")
F(u, "VDC", "'H's' and 'ages' differ in {/tʃ/ and /dʒ/|/ʃ/ and /ʒ/}.", "H's /ˈeɪtʃɪz/ – ages /ˈeɪdʒɪz/.")
F(u, "VDC", "'clothes' ends in {/ðz/|/ðs/}.", "/ð/ hữu thanh → /z/.")
F(u, "VDC", "'Rose's' has {two|one} syllables.", "/ˈrəʊzɪz/ – /z/ + /ɪz/.")
F(u, "VDC", "'The crowd cheered' vs 'The crowd jeered' differ in {/tʃ/ and /dʒ/|/ʃ/ and /tʃ/}.", "cheered /tʃɪəd/ – jeered /dʒɪəd/.")
F(u, "VDC", "Both 'watched' and 'stopped' end in /t/ but {'started'|'stopped'} ends in /ɪd/.", "start tận cùng /t/ → /ɪd/.")
F(u, "VDC", "In 'Children today eat too much junk food', 'junk' begins with {/dʒ/|/tʃ/}.", "junk /dʒʌŋk/ – chunk /tʃʌŋk/.")
F(u, "VDC", "'surge' and 'search' differ in the final {/dʒ/ and /tʃ/|/ʒ/ and /ʃ/}.", "surge /sɜːdʒ/ – search /sɜːtʃ/.")
F(u, "VDC", "'differences' ends in {/ɪz/|/s/}.", "difference tận cùng /s/ → /ɪz/.")
F(u, "VDC", "'Steve's' ends in {/z/|/s/}.", "Steve /stiːv/ tận cùng /v/ hữu thanh → /z/.")

# =====================================================================
u = unit(9, "Unit 9: Consonants 4, Connected Speech 1", "Âm răng /θ/, /ð/ · Dạng rút gọn (contractions)")
F(u, "NB", "There are {two|three} English dental consonant sounds: /θ/ and /ð/.", "Hai âm răng.")
F(u, "NB", "/θ/ is {voiceless|voiced}.", "Thổi hơi, không dùng giọng.")
F(u, "NB", "/ð/ is {voiced|voiceless}.", "Phát /θ/ rồi dùng giọng → /ð/.")
F(u, "NB", "For dental consonants, the tongue tip is placed lightly against {the upper front teeth|the alveolar ridge}.", "Đầu lưỡi chạm nhẹ cạnh răng cửa trên.")
F(u, "NB", "When making /θ/, you {should not|should} stick your tongue far out of your mouth.", "Chỉ thấy một chút đầu lưỡi giữa hai hàm răng.")
F(u, "NB", "For /θ/, you blow air out between your tongue and {top teeth|lips}.", "Thổi hơi qua khe giữa lưỡi và răng trên.")
F(u, "NB", "The letters 'th' can be pronounced {/θ/ or /ð/|only /θ/}.", "think /θ/ – this /ð/.")
F(u, "NB", "The course advises using contractions after {pronouns|every noun}.", "I'm, you're, she's…")
F(u, "NB", "Contractions make English sound more natural and {friendlier|more formal}.", "Theo giáo trình.")
F(u, "NB", "'won't' is the contraction of {'will not'|'want not'}.", "won't = will not.")
F(u, "NB", "'can't' is the contraction of {'cannot'|'can it'}.", "can't = cannot.")
F(u, "NB", "'I'd' can stand for 'I would' or 'I {had|did}'.", "'d = would / had.")
F(u, "NB", "'she's' can stand for 'she is' or 'she {has|was}'.", "'s = is / has.")
F(u, "TH", "The contact between tongue and teeth for /θ/ must be {loose enough to let air pass|tight enough to stop the air}.", "Âm xát: hơi phải thoát ra được.")
F(u, "TH", "/θ/ and /ð/ differ in {voicing|place of articulation}.", "Cùng vị trí (răng), khác hữu/vô thanh.")
F(u, "TH", "Grammar words such as 'the', 'this', 'they' and 'there' begin with {/ð/|/θ/}.", "Hư từ/đại từ với 'th' đầu từ thường là /ð/.")
F(u, "TH", "'breath' (noun) ends in /θ/, while 'breathe' (verb) ends in {/ð/|/θ/}.", "breath /breθ/ – breathe /briːð/.")
F(u, "TH", "'cloth' ends in /θ/, while 'clothe' (= to put clothes on) ends in {/ð/|/θ/}.", "clothe /kləʊð/.")
F(u, "TH", "Putting a finger in front of your mouth and touching it with your tongue helps you produce {/θ/ and /ð/|/f/ and /v/}.", "Mẹo luyện âm răng.")
F(u, "TH", "Ordinal numbers such as 'fourth' and 'fifth' end in {/θ/|/ð/}.", "fourth /fɔːθ/, fifth /fɪfθ/.")
F(u, "TH", "Mixing up /θ/ and /t/ can turn 'thought' into {'taught'|'fought'}.", "thought /θɔːt/ – taught /tɔːt/.")
F(u, "TH", "Using full forms like 'I am' and 'I will' everywhere in speech can sound {less natural|more natural}.", "Văn nói tự nhiên dùng dạng rút gọn.")
F(u, "TH", "In 'They aren't home yet', 'aren't' is the contraction of {'are not'|'were not'}.", "aren't = are not.")
F(u, "TH", "'weren't' is the contraction of {'were not'|'will not'}.", "weren't = were not.")
for w, tr, r, x in [("think", "θɪŋk", "θ", "ð"), ("three", "θriː", "θ", "ð"), ("north", "nɔːθ", "θ", "ð"), ("health", "helθ", "θ", "ð"),
                    ("athlete", "ˈæθliːt", "θ", "ð"), ("author", "ˈɔːθə", "θ", "ð"), ("method", "ˈmeθəd", "θ", "ð"), ("Thursday", "ˈθɜːzdeɪ", "θ", "ð"),
                    ("truth", "truːθ", "θ", "ð"), ("theory", "ˈθɪəri", "θ", "ð"), ("youth", "juːθ", "θ", "ð"), ("beneath", "bɪˈniːθ", "θ", "ð"),
                    ("them", "ðem", "ð", "θ"), ("other", "ˈʌðə", "ð", "θ"), ("clothes", "kləʊðz", "ð", "θ"), ("their", "ðeə", "ð", "θ"),
                    ("leather", "ˈleðə", "ð", "θ"), ("weather", "ˈweðə", "ð", "θ"), ("smooth", "smuːð", "ð", "θ"), ("although", "ɔːlˈðəʊ", "ð", "θ"),
                    ("together", "təˈɡeðə", "ð", "θ"), ("breathe", "briːð", "ð", "θ"), ("rather", "ˈrɑːðə", "ð", "θ"), ("anything", "ˈeniθɪŋ", "θ", "ð")]:
    sound(u, w, "th", tr, r, x)
for s1, full, wrong in [("I'm a student.", "I am", "I was"), ("I've already seen that.", "I have", "I had"), ("She's an artist.", "she is", "she has"),
                        ("She's lived here since May.", "she has", "she is"), ("I'd like French fries.", "I would", "I had"), ("We'd never gone there.", "we had", "we would"),
                        ("If I were you, I'd do it.", "I would", "I had"), ("You'll like the movie.", "you will", "you would"), ("She won't go.", "will not", "would not"),
                        ("They're probably stuck in traffic.", "they are", "they were"), ("We've got time.", "we have", "we had"), ("He's from California.", "he is", "he has")]:
    F(u, "VD", "In '%s', the contraction stands for {'%s'|'%s'}." % (s1, full, wrong), "Dựa vào ngữ pháp phía sau: '%s'." % full)
F(u, "VDC", "In 'they thought that', the 'th' sounds are {/ð/, /θ/, /ð/|/θ/, /θ/, /ð/} in order.", "they /ð/ – thought /θ/ – that /ð/.")
F(u, "VDC", "In 'this method', 'this' has /ð/ and 'method' has {/θ/|/ð/}.", "method /ˈmeθəd/.")
F(u, "VDC", "'north' has /θ/, but 'northern' has {/ð/|/θ/}.", "northern /ˈnɔːðən/.")
F(u, "VDC", "'southern' is pronounced {/ˈsʌðən/|/ˈsaʊθən/}.", "south /saʊθ/ nhưng southern /ˈsʌðən/: đổi cả nguyên âm và phụ âm.")
F(u, "VDC", "In 'a further theme', 'further' has /ð/ and 'theme' has {/θ/|/ð/}.", "further /ˈfɜːðə/, theme /θiːm/.")
F(u, "VDC", "In 'the growth rate', 'the' has /ð/ and 'growth' has {/θ/|/ð/}.", "growth /ɡrəʊθ/.")
F(u, "VDC", "Among 'this, that, think, though', the word with /θ/ is {'think'|'though'}.", "think /θɪŋk/; các từ còn lại /ð/.")
F(u, "VDC", "Among 'weather, another, anything, the other', the word with /θ/ is {'anything'|'another'}.", "anything /ˈeniθɪŋ/.")
F(u, "VDC", "In 'I've heard she's a professional skater', 'she's' means {'she is'|'she has'}.", "she's + danh từ → she is.")
F(u, "VDC", "In 'She doesn't work here anymore', 'doesn't' is the contraction of {'does not'|'did not'}.", "doesn't = does not.")
F(u, "VDC", "In 'I'd like to visit all 50 states before I'm 30', 'I'd' means {'I would'|'I had'}.", "I'd like = I would like.")
F(u, "VDC", "In 'Where's he going?', the contraction 's means {'is'|'has'}.", "Where is he going?")
F(u, "VDC", "In 'He's been to Thailand', the contraction 's means {'has'|'is'}.", "he has been → 's = has.")
F(u, "VDC", "'mouth' (noun) ends in /θ/, but the verb 'mouth' ends in {/ð/|/θ/}.", "mouth (v) /maʊð/.")

# =====================================================================
u = unit(10, "Unit 10: Consonants 5, Connected Speech 2", "Bán nguyên âm /w/, /j/ · Biến âm khi nối: /t/+/j/ → /tʃ/, /d/+/j/ → /dʒ/")
F(u, "NB", "Glide consonants are also called approximants or {semi-vowels|stops}.", "Âm lướt = âm tiếp cận = bán nguyên âm.")
F(u, "NB", "The two main English glides are {/w/ and /j/|/l/ and /r/}.", "/l/ và /r/ là âm lỏng (liquids).")
F(u, "NB", "For glides, the articulators come close together with {minimal closure|full closure}.", "Không đóng hoàn toàn.")
F(u, "NB", "To make /w/, first practise {/uː/|/iː/}, then round your lips hard.", "Từ /uː/ tròn môi rồi thả nhanh.")
F(u, "NB", "To make /j/, start to say {/iː/|/uː/} and quickly move to the next sound.", "Bắt đầu như /iː/ rồi chuyển nhanh.")
F(u, "NB", "When making /j/, the tongue {should not touch|should touch} the roof of the mouth.", "Chạm vòm miệng sẽ thành âm giống /dʒ/.")
F(u, "NB", "When a word ends in /t/ and the next begins with /j/, the result is often {/tʃ/|/dʒ/}.", "/t/ + /j/ → /tʃ/.")
F(u, "NB", "When a word ends in /d/ and the next begins with /j/, the result is often {/dʒ/|/tʃ/}.", "/d/ + /j/ → /dʒ/.")
F(u, "NB", "In natural spoken English, there is {no space|a clear pause} between words.", "Lời nói tự nhiên liền mạch.")
F(u, "NB", "In 'who', 'whole', 'wrong' and 'write', the initial 'w' is {not pronounced /w/|pronounced /w/}.", "who /huː/, whole /həʊl/, wrong /rɒŋ/, write /raɪt/.")
F(u, "NB", "'one', 'once' and 'anyone' are pronounced with {a /w/ sound|no /w/ sound}.", "one /wʌn/, once /wʌns/.")
F(u, "TH", "If the tongue touches the roof of the mouth for /j/, it may sound like {/dʒ/|/w/}.", "Lỗi thường gặp: yes → 'jes'.")
F(u, "TH", "A 'w' at the end of a word, as in 'how', 'new', 'saw', is {usually not pronounced as /w/|pronounced /w/}.", "how /haʊ/, new /njuː/, saw /sɔː/.")
F(u, "TH", "Recognising sound changes helps you {understand conversational English|improve your handwriting}.", "Giáo trình: cải thiện nghe hiểu và độ trôi chảy.")
F(u, "TH", "Making smooth connections between words improves your {fluency|spelling}.", "Theo giáo trình.")
F(u, "TH", "'news' is /njuːz/ in British English but often {/nuːz/|/njuːs/} in American English.", "GB /njuːz/ – US /nuːz/.")
F(u, "TH", "'Tuesday' is {/ˈtjuːzdeɪ/|/ˈtuːzdeɪ/} in GB English.", "US: /ˈtuːzdeɪ/.")
F(u, "TH", "A /j/ is often pronounced before /uː/ even after a consonant, as in {'music'|'moon'}.", "music /ˈmjuːzɪk/, cube /kjuːb/.")
F(u, "TH", "'use' as a verb ends in /z/, while 'use' as a noun ends in {/s/|/z/}; both begin with /j/.", "use (v) /juːz/ – use (n) /juːs/.")
F(u, "TH", "'jail' and 'Yale' contrast {/dʒ/ and /j/|/ʒ/ and /j/}.", "jail /dʒeɪl/ – Yale /jeɪl/.")
F(u, "TH", "Linked forms like 'Did you' → /dɪdʒə/ are {normal in natural speech|always errors}.", "Biến âm là hiện tượng tự nhiên.")
for w, tr, r, x in [("use", "juːz", "j", "w"), ("music", "ˈmjuːzɪk", "j", "w"), ("cube", "kjuːb", "j", "w"), ("menu", "ˈmenjuː", "j", "w"),
                    ("university", "ˌjuːnɪˈvɜːsəti", "j", "w"), ("few", "fjuː", "j", "w"), ("view", "vjuː", "j", "w"), ("beautiful", "ˈbjuːtɪfl", "j", "w"),
                    ("queue", "kjuː", "j", "w"), ("Europe", "ˈjʊərəp", "j", "w"), ("one", "wʌn", "w", "j"), ("quiet", "ˈkwaɪət", "w", "j"),
                    ("question", "ˈkwestʃən", "w", "j"), ("language", "ˈlæŋɡwɪdʒ", "w", "j"), ("square", "skweə", "w", "j"), ("twelve", "twelv", "w", "j")]:
    F(u, "VD", "'%s' contains the glide {/%s/|/%s/}." % (w, r, x), "%s /%s/." % (w, tr))
for w, tr in [("who", "huː"), ("whole", "həʊl"), ("wrong", "rɒŋ"), ("write", "raɪt"), ("answer", "ˈɑːnsə"), ("two", "tuː"), ("how", "haʊ"), ("new", "njuː")]:
    F(u, "VD", "In '%s', the letter 'w' is {not pronounced as /w/|pronounced as /w/}." % w, "%s /%s/ – không có âm /w/." % (w, tr))
for base, j, ans, bad in [("air", "w", "where", "year"), ("ear", "j", "year", "where"), ("eight", "w", "weight", "yet"), ("ill", "w", "will", "yell"),
                          ("or", "w", "war", "your"), ("eyes", "w", "wise", "yes"), ("all", "w", "wall", "yell"), ("eye", "w", "why", "yay")]:
    F(u, "VD", "Adding /%s/ before '%s' makes the word {'%s'|'%s'}." % (j, base, ans, bad), "/%s/ + %s → %s (nghĩ theo âm, không theo chữ)." % (j, base, ans))
for ph, tr, r, x in [("Where did you go?", "dɪdʒə", "dʒ", "tʃ"), ("Don't you know?", "dəʊntʃə", "tʃ", "dʒ"), ("Would you open the door?", "wʊdʒə", "dʒ", "tʃ"),
                     ("Can't you wait?", "kɑːntʃə", "tʃ", "dʒ"), ("I need your help.", "niːdʒɔː", "dʒ", "tʃ"), ("What you said was funny.", "wɒtʃə", "tʃ", "dʒ"),
                     ("Haven't you eaten?", "hævntʃə", "tʃ", "dʒ"), ("Could you repeat that?", "kʊdʒə", "dʒ", "tʃ"), ("Did you hear that?", "dɪdʒə", "dʒ", "tʃ"),
                     ("Why didn't you call me?", "dɪdntʃə", "tʃ", "dʒ"), ("Nice to meet you.", "miːtʃə", "tʃ", "dʒ"), ("Did you eat your vegetables?", "dɪdʒə", "dʒ", "tʃ")]:
    F(u, "VDC", "In '%s', the linked words contain {/%s/|/%s/}." % (ph, r, x), "/%s/ – %s." % (tr, "/t/ + /j/ → /tʃ/" if r == "tʃ" else "/d/ + /j/ → /dʒ/"))
F(u, "VDC", "'What did you do yesterday?' in natural speech is close to {/wɒtdɪdʒəduːˈjestədeɪ/|/wɒt dɪd juː duː ˈjestədeɪ/}.", "Không có khoảng trống; did + you → /dɪdʒə/.")
F(u, "VDC", "'Their son went to Yale' and '...to jail' differ in {/j/ vs /dʒ/|/w/ vs /j/}.", "Yale /jeɪl/ – jail /dʒeɪl/.")
F(u, "VDC", "'I didn't get the yolk' vs '...the joke' contrast {/j/ and /dʒ/|/j/ and /ʒ/}.", "yolk /jəʊk/ – joke /dʒəʊk/.")

# =====================================================================
u = unit(11, "Unit 11: Consonants 6, Intonation 1", "Âm lỏng /l/, /r/ · Âm thanh hầu /h/ · Ngữ điệu câu hỏi lựa chọn, câu hỏi đuôi, liệt kê")
F(u, "NB", "/l/ and /r/ are called {liquid|nasal} consonants.", "Âm lỏng (liquids).")
F(u, "NB", "Liquids are so called because of their {flowing quality|nasal quality}.", "Dễ hoà với nguyên âm và phụ âm lân cận.")
F(u, "NB", "For /l/, the tip of the tongue is placed against the {tooth ridge|soft palate}.", "Đầu lưỡi chạm lợi.")
F(u, "NB", "For /l/, air flows {around the sides of the tongue|through the nose}.", "Âm cạnh lưỡi.")
F(u, "NB", "For /r/, the tongue tip curves back and up {without touching|firmly touching} the roof of the mouth.", "Không chạm vòm miệng.")
F(u, "NB", "For /r/, the lips are {slightly rounded|spread wide}.", "Môi hơi tròn.")
F(u, "NB", "/h/ is the only {glottal|dental} consonant in English.", "Âm thanh hầu duy nhất.")
F(u, "NB", "/h/ is made by friction as air passes through the gap between the {vocal cords|lips}.", "Khe thanh môn (glottis).")
F(u, "NB", "For /h/, you {do not|do} use your voice.", "/h/ vô thanh.")
F(u, "NB", "Intonation is the rise and fall in the {pitch|speed} of the voice.", "Ngữ điệu = lên xuống cao độ giọng.")
F(u, "NB", "In a list, intonation rises on each item except the last, which {falls|rises}.", "Mục cuối: giọng xuống.")
F(u, "NB", "A choice question ending in a fall asks the listener to {choose one option|answer yes or no}.", "Kiểu câu hỏi lựa chọn điển hình.")
F(u, "NB", "A choice question ending in a rise expects the answer {yes or no|one of the options}.", "Lên giọng cuối → trả lời có/không.")
F(u, "NB", "A tag question with a falling tag shows that the speaker {expects agreement|is really asking}.", "Giống câu trần thuật.")
F(u, "NB", "A tag question with a rising tag shows that the speaker {is not sure|is certain}.", "Giống câu hỏi Yes/No.")
F(u, "TH", "Choice questions begin with an auxiliary verb and connect the choices with {'or'|'and'}.", "Do you like tea or coffee?")
F(u, "TH", "In a tag question, the first part ends with a {fall|rise}.", "Phần đầu xuống giọng; phần đuôi tuỳ mức độ chắc chắn.")
F(u, "TH", "A falling tag question has the same intonation as {a statement|a yes/no question}.", "Không thực sự hỏi.")
F(u, "TH", "There is {no simple|a simple one-to-one} relationship between intonation and meaning in English.", "Học các mẫu chung rồi nghe thêm.")
F(u, "TH", "The 'l' in 'talk', 'walk', 'chalk' and 'folk' is {silent|pronounced}.", "l câm sau /ɔː/ hoặc /əʊ/ trước phụ âm.")
F(u, "TH", "The 'l' in 'should', 'could' and 'would' is {silent|pronounced}.", "/ʃʊd/, /kʊd/, /wʊd/.")
F(u, "TH", "The 'h' in 'hour', 'heir' and 'honest' is {silent|pronounced}.", "/ˈaʊə/, /eə/, /ˈɒnɪst/.")
F(u, "TH", "A rising item in the middle of a list signals that the list {is not finished|is finished}.", "Giọng xuống ở mục cuối báo hiệu kết thúc.")
F(u, "TH", "'right' and 'light' contrast {/r/ and /l/|/r/ and /w/}.", "Cặp tối thiểu /r/ – /l/.")
F(u, "TH", "'air' and 'hair' differ only in {the presence of /h/|the vowel}.", "air /eə/ – hair /heə/.")
for w, tr, r in [("calm", "kɑːm", True), ("half", "hɑːf", True), ("palm", "pɑːm", True), ("yolk", "jəʊk", True), ("chalk", "tʃɔːk", True), ("calf", "kɑːf", True),
                 ("film", "fɪlm", False), ("help", "help", False), ("milk", "mɪlk", False), ("cold", "kəʊld", False), ("salt", "sɔːlt", False)]:
    F(u, "VD", "The 'l' in '%s' is {%s|%s}." % (w, "silent" if r else "pronounced", "pronounced" if r else "silent"), "%s /%s/." % (w, tr))
for w, tr, r in [("hour", "ˈaʊə", True), ("heir", "eə", True), ("honesty", "ˈɒnəsti", True), ("honorable", "ˈɒnərəbl", True), ("ghost", "ɡəʊst", True),
                 ("rhythm", "ˈrɪðəm", True), ("vehicle", "ˈviːəkl", True), ("humid", "ˈhjuːmɪd", False),
                 ("behind", "bɪˈhaɪnd", False), ("inherit", "ɪnˈherɪt", False), ("alcohol", "ˈælkəhɒl", False), ("unhappy", "ʌnˈhæpi", False),
                 ("behave", "bɪˈheɪv", False)]:
    F(u, "VD", "The 'h' in '%s' is {%s|%s}." % (w, "silent" if r else "pronounced", "pronounced" if r else "silent"), "%s /%s/." % (w, tr))
F(u, "VD", "'Lincoln' is pronounced {/ˈlɪŋkən/|/ˈlɪŋkəln/}.", "Chữ l thứ hai câm.")
F(u, "VD", "'colonel' is pronounced {/ˈkɜːnl/|/ˈkɒlənel/}.", "Từ đặc biệt: colonel /ˈkɜːnl/.")
F(u, "VDC", "Asked 'Would you like to go to a movie or a concert? ↘', a suitable answer is {'A movie, please.'|'Yes, I would.'}", "Giọng xuống → chọn một phương án.")
F(u, "VDC", "Asked 'Do you like to swim or sunbathe? ↗', a natural answer is {'Yes, I like both.'|'I like to swim.'}", "Giọng lên → câu hỏi Yes/No.")
F(u, "VDC", "'You didn't win the lottery, did you? ↘' means the speaker sounds {confident|unsure}.", "Đuôi xuống → chắc chắn, mong đồng ý.")
F(u, "VDC", "'The banks will be closed on Monday, won't they? ↗' means the speaker {is checking information|is sure}.", "Đuôi lên → không chắc, thực sự hỏi.")
F(u, "VDC", "'Wonderful view from up here, isn't it?' is most likely said with a {falling|rising} tag.", "Câu bình luận, mong người nghe đồng tình.")
F(u, "VDC", "'beef, lamb, chicken' with a rise on 'chicken' signals the list is {unfinished|finished}.", "Mục cuối lên giọng → chưa hết.")
F(u, "VDC", "'March, April, May' with a fall on 'May' signals the list is {finished|unfinished}.", "Mục cuối xuống giọng → đã hết.")
F(u, "VDC", "'Larry is collecting the papers' vs '...correcting...' contrast {/l/ and /r/|/l/ and /n/}.", "collecting – correcting.")
F(u, "VDC", "'Please eat up the chicken' vs 'Please heat up the chicken' differ in {/h/|the vowel}.", "eat /iːt/ – heat /hiːt/.")
F(u, "VDC", "'The children are praying' vs '...playing' contrast {/r/ and /l/|/p/ and /b/}.", "praying – playing.")
F(u, "VDC", "In 'How do you want your steak: rare, medium, well-done ↘', 'well-done' has {falling|rising} intonation.", "Mục cuối của danh sách khép → xuống giọng.")
F(u, "VDC", "'Give me the light package – not the heavy one' shows the word said was {'light'|'right'}.", "light (nhẹ) ↔ heavy.")
F(u, "VDC", "Saying 'I ate ice cream' as 'I hate ice cream' by adding /h/ {changes the meaning|does not change the meaning}.", "ate – hate.")

# =====================================================================
u = unit(12, "Unit 12: Consonants 7, Intonation 2", "Âm mũi /m/, /n/, /ŋ/ · Ngữ điệu câu trần thuật, câu hỏi Yes/No, Wh-")
F(u, "NB", "Nasal consonants are produced when the soft palate (velum) is {lowered|raised}.", "Hạ ngạc mềm → hơi thoát qua mũi.")
F(u, "NB", "There are {three|two} English nasal consonants: /m/, /n/ and /ŋ/.", "Ba âm mũi.")
F(u, "NB", "For /m/, you {close|open} your lips.", "/m/: mím môi, dùng giọng, hơi ra mũi.")
F(u, "NB", "For /n/, the tongue tip is on the roof of the mouth just {behind the top teeth|at the back}.", "/n/: đầu lưỡi sau răng trên, không mím môi.")
F(u, "NB", "For /ŋ/, the {back|tip} of the tongue touches the back of the roof of the mouth.", "Cuống lưỡi chạm ngạc mềm.")
F(u, "NB", "/m/, /n/ and /ŋ/ are all {voiced|voiceless}.", "Đều dùng giọng.")
F(u, "NB", "The letters 'ng' at the end of a word are always pronounced {/ŋ/|/ŋɡ/}.", "sing /sɪŋ/, song /sɒŋ/.")
F(u, "NB", "Intonation usually rises or falls after the {strongest|first} word in a sentence.", "Thay đổi cao độ sau từ mạnh nhất.")
F(u, "NB", "Falling intonation in a statement shows you are {sure|unsure}.", "Câu trần thuật chắc chắn → xuống giọng.")
F(u, "NB", "Yes/No questions usually have {rising|falling} intonation.", "Do you want to come? ↗")
F(u, "NB", "Wh-questions asking for information usually have {falling|rising} intonation.", "Where's Hamilton Hall? ↘")
F(u, "NB", "Intonation is described as the {music|grammar} of your voice.", "Theo giáo trình.")
F(u, "TH", "Rising intonation on a statement can show that you {are not sure|are certain}.", "Up the stairs, right? ↗")
F(u, "TH", "Rising intonation can show that you {have not finished|have finished} speaking.", "Giọng lên giữa chừng → còn nói tiếp.")
F(u, "TH", "Falling intonation can show that you {have finished|want to continue} speaking.", "Xuống giọng → kết thúc lượt lời.")
F(u, "TH", "Rising intonation on a question word is used when you {want a repetition|want new information}.", "What? ↗ = Bạn nói lại được không?")
F(u, "TH", "When another syllable follows 'ng', the 'g' is {sometimes pronounced and sometimes not|always pronounced}.", "finger /ŋɡ/ nhưng singer /ŋ/.")
F(u, "TH", "Using correct intonation makes your English {easier to understand|less natural}.", "Theo giáo trình.")
F(u, "TH", "'mail' and 'nail' contrast {/m/ and /n/|/n/ and /ŋ/}.", "/meɪl/ – /neɪl/.")
F(u, "TH", "'ran' and 'rang' contrast {/n/ and /ŋ/|/m/ and /n/}.", "/ræn/ – /ræŋ/.")
F(u, "TH", "During /m/, /n/ and /ŋ/, air comes out through {the nose|the mouth only}.", "Âm mũi.")
for w, tr, r in [("finger", "ˈfɪŋɡə", "ŋɡ"), ("singer", "ˈsɪŋə", "ŋ"), ("longer", "ˈlɒŋɡə", "ŋɡ"), ("language", "ˈlæŋɡwɪdʒ", "ŋɡ"), ("ringing", "ˈrɪŋɪŋ", "ŋ"),
                 ("England", "ˈɪŋɡlənd", "ŋɡ"), ("youngest", "ˈjʌŋɡɪst", "ŋɡ"), ("banging", "ˈbæŋɪŋ", "ŋ"), ("hungry", "ˈhʌŋɡri", "ŋɡ"), ("singing", "ˈsɪŋɪŋ", "ŋ")]:
    F(u, "VD", "In '%s', the first 'ng' is pronounced {/%s/|/%s/}." % (w, r, "ŋ" if r == "ŋɡ" else "ŋɡ"), "%s /%s/." % (w, tr))
for w, tr, r, x in [("comb", "kəʊm", "m", "n"), ("cone", "kəʊn", "n", "m"), ("gum", "ɡʌm", "m", "n"), ("dumb", "dʌm", "m", "n"), ("done", "dʌn", "n", "m"),
                    ("tongue", "tʌŋ", "ŋ", "n"), ("wing", "wɪŋ", "ŋ", "n"), ("fans", "fænz", "n", "ŋ"), ("bang", "bæŋ", "ŋ", "n"), ("Ron", "rɒn", "n", "ŋ")]:
    F(u, "VD", "The final nasal sound in '%s' is {/%s/|/%s/}." % (w, r, x), "%s /%s/." % (w, tr))
for s1, r in [("Do you want to come?", "rising"), ("Where's Hamilton Hall?", "falling"), ("I'm training on Sunday.", "falling"), ("Have you ever been to a formal dinner?", "rising"),
              ("What time does it start? (asking for information)", "falling"), ("Is it far from here?", "rising")]:
    F(u, "VD", "'%s' normally ends with {%s|%s} intonation." % (s1, r, "falling" if r == "rising" else "rising"),
      "%s." % ("Câu hỏi Yes/No → lên giọng" if r == "rising" else "Wh-question hỏi thông tin / câu trần thuật chắc chắn → xuống giọng"))
F(u, "VDC", "'Up the stairs, right?' is said with {rising|falling} intonation because the speaker is checking.", "Kiểm tra lại thông tin → lên giọng.")
F(u, "VDC", "'There are a lot of forks and glasses, right?' ends with a {rise|fall} because Joe is not sure.", "Không chắc → lên giọng.")
F(u, "VDC", "A: 'Meet me at 7.' B: 'What time?' ↗ — B {wants A to repeat|is asking a new question}.", "Wh-word lên giọng → yêu cầu nhắc lại.")
F(u, "VDC", "'Of course. No texting at the table.' said with a fall shows the speaker is {sure and finished|unsure}.", "Xuống giọng → chắc chắn, kết thúc.")
F(u, "VDC", "'singer' rhymes with 'ringer' but not with {'finger'|'bringer'}.", "singer /ˈsɪŋə/ – finger /ˈfɪŋɡə/.")
F(u, "VDC", "'long' has /ŋ/, while its comparative 'longer' has {/ŋɡ/|/ŋ/}.", "longer /ˈlɒŋɡə/.")
F(u, "VDC", "'Isn't the homework dumb?' vs '...done?' contrast the final {/m/ and /n/|/n/ and /ŋ/}.", "dumb /dʌm/ – done /dʌn/.")
F(u, "VDC", "'I'd love a win' vs 'I'd love a wing' contrast {/n/ and /ŋ/|/m/ and /ŋ/}.", "win /wɪn/ – wing /wɪŋ/.")
F(u, "VDC", "'Were you surprised by the ban/bang?' – 'bang' ends in {/ŋ/|/ŋɡ/}.", "bang /bæŋ/.")
