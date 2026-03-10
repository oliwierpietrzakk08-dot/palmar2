import os

base_dir = '/Users/oliwier/PAL-MAR'

# We create small HTML files so let's simply load index.html as a template, 
# then replace the <main> block, while stripping hero/contact etc.
with open(os.path.join(base_dir, 'index.html'), 'r', encoding='utf-8') as f:
    template_content = f.read()

# Zbudujemy nową nawigację
new_nav = '''<ul class="nav-list">
                        <li><a href="/o-nas/" class="nav-link">O nas</a></li>
                        <li><a href="/pielegnacja/" class="nav-link">Pielęgnacja zieleni</a></li>
                        <li><a href="/wycinka/" class="nav-link">Wycinka drzew</a></li>
                        <li><a href="/tuje/" class="nav-link">Tuje</a></li>
                        <li><a href="/cennik/" class="nav-link">Cennik</a></li>
                        <li><a href="/realizacje/" class="nav-link">Realizacje</a></li>
                        <li><a href="/kontakt/" class="nav-link">Kontakt</a></li>
                        <li class="nav-mobile-cta"><a href="tel:+48783672957" class="btn btn-accent"><i class="fa-solid fa-phone"></i> Zadzwoń teraz</a></li>
                    </ul>'''

def apply_template(text_content, title, relative_path='../'):
    # Wytnij wszystko między </header> a <footer
    start_cut = template_content.find('</header>') + len('</header>')
    end_cut = template_content.find('<footer')
    
    head_header = template_content[:start_cut]
    footer_end = template_content[end_cut:]
    
    # Podmień ścieżki
    head_header = head_header.replace('href="style.css"', f'href="{relative_path}style.css"')
    footer_end = footer_end.replace('src="script.js"', f'src="{relative_path}script.js"')
    head_header = head_header.replace('src="/logo.jpg"', f'src="{relative_path}logo.jpg"')
    
    # Podmień tytuł
    import re
    head_header = re.sub(r'<title>.*?</title>', f'<title>{title} - PalMar</title>', head_header)
    
    # Podmień nawigację
    head_header = re.sub(r'<ul class="nav-list">.*?</ul>', new_nav, head_header, flags=re.DOTALL)
    
    # Dla Strony Głównej musimy wrzucić nową nav do samego index.html
    
    body = f'''
    <main style="padding: 120px 0 60px;">
        <div class="container">
            <h1 class="section-title" style="margin-bottom: 2rem;">{title}</h1>
            <div class="content-body" style="font-size: 1.1rem; line-height: 1.8; color: var(--text-main);">
                {text_content}
            </div>
        </div>
    </main>
    '''
    return head_header + body + footer_end

# === DEFINIOWANIE TREŚCI ===

o_nas_text = '''
<p>Firma PALMAR powstała stosunkowo niedawno w 2021 roku,  ale doświadczenie naszej załogi jest niemałe , działamy od wielu lat w branży. Działamy głównie na terenie powiatu łowickiego, ale przyjmujemy też zlecenia z innych obszarów.</p>
<p>Pomożemy w zaprojektowaniu i utrzymaniu ogrodów i terenów.</p>
<h3 style="margin-top: 2rem; margin-bottom: 1rem;">Co wyróżnia nas na tle konkurencji?</h3>
<ul style="list-style-type: disc; margin-left: 20px; margin-bottom: 2rem;">
    <li>Jakość – dzięki której zyskujemy zaufanie</li>
    <li>Terminowość – szanujemy czas klienta</li>
    <li>Konkurencyjne ceny – odbiorcy do nas wracają, a nowi są najczęściej z polecenia</li>
    <li>Indywidualne podejście do każdego klienta</li>
    <li>Najnowszy park maszynowy</li>
    <li>Własny transport</li>
</ul>
<p><strong>Nadal zastanawiasz się czy jesteś w odpowiednim miejscu….gwarantujemy, że TAK!</strong></p>
'''

pielegnacja_text = '''
<p>Oferujmy usługi :  pielęgnacja i utrzymania terenów zielonych na działkach prywatnych oraz terenach przemysłowych, sportowych oraz w miejscach publicznych. Świadczymy usługi w zakresie pielęgnacji i utrzymania terenów zieleni w cyklach wieloletnich oraz interwencyjnie.</p>
<p>Świadczymy usługi z zakresu nawożenia, areacji, dosiewki oraz koszenia trawników, przycinania, cięcia oraz formowania drzew i krzewów, a także pielenia, dosadzania czy niwelacji terenów zielonych.</p>
<h3 style="margin-top: 2rem; margin-bottom: 1rem;">Oferujemy takie usługi jak:</h3>
<ul style="list-style-type: disc; margin-left: 20px;">
    <li>koszenie trawy</li>
    <li>przycinanie krzewów, żywopłotów</li>
    <li>karczowanie zarośli</li>
    <li>wykaszanie przerośniętych traw, zarośli</li>
    <li>cięcia formujące, odmładzające, korygujące roślin</li>
    <li>odchwaszczanie</li>
    <li>wycinka i pielęgnacja drzew</li>
    <li>ścinkę i formowanie drzew</li>
    <li>sadzenie drzew i krzewów</li>
    <li>nawożenie trawników oraz drzew, krzewów i bylin</li>
    <li>renowacja trawników</li>
    <li>podlewanie, nawożenie trawników</li>
    <li>aeracja trawników</li>
    <li>ochrona chemiczna roślin przed owadami i grzybami</li>
</ul>
'''

wycinka_text = '''
<p>Nasza firma oferuje następujące usługi:</p>
<h3 style="margin-top: 2rem; margin-bottom: 1rem;">Wycinka drzew</h3>
<ul style="list-style-type: disc; margin-left: 20px; margin-bottom: 2rem;">
    <li>metodą tradycyjną (obalanie w całości).</li>
    <li>trudnych z wykorzystaniem metod alpinistycznych.</li>
    <li>na cmentarzach metodami alpinistycznymi</li>
    <li>z podnośnika.</li>
</ul>

<h3 style="margin-top: 2rem; margin-bottom: 1rem;">Cięcie drzew</h3>
<ul style="list-style-type: disc; margin-left: 20px; margin-bottom: 2rem;">
    <li>sanitarne: usuwanie konarów i gałęzi chorych, martwych, połamanych.</li>
    <li>pielęgnacyjne wykonywane w celu poprawienia stanu zdrowotnego lub stanu technicznego</li>
    <li>Cięcia techniczne: korygowanie drzew kolidujących z budynkami, liniami energetycznymi.</li>
</ul>

<h3 style="margin-top: 2rem; margin-bottom: 1rem;">Usługi dodatkowe towarzyszące</h3>
<ul style="list-style-type: disc; margin-left: 20px;">
    <li>Wywóz oraz utylizacja drewna i gałęzi.</li>
    <li>Zrębkowanie gałęzi</li>
    <li>Frezowanie pni</li>
</ul>
'''

tuje_text = '''
<p>Tuje przycina się głównie w celu nadania im odpowiedniego kształtu i kontroli wielkości. Zwykle krzewy te tworzą żywopłoty, a cięcie ułatwia formowanie pożądanego kształtu i rozmiaru. Zbyt duże krzewy są trudniejsze w pielęgnacji. Mają zwiększone zapotrzebowanie na wodę i składniki odżywcze.</p>
<p>Częstotliwość cięcia i technika zależą od odmiany tui i przeznaczenia.</p>
<p>Obcinanie tui w niewłaściwym czasie może doprowadzić do przemarznięcia rośliny, a w konsekwencji do brązowienia igieł i nawet uschnięcia całego krzewu. Z kolei zbyt głębokie cięcie sprawia, że gałęzie przestają dalej rosnąć.</p>

<h3 style="margin-top: 2rem; margin-bottom: 1rem;">Chętnie pomożemy w tym temacie</h3>
<p>Choć czyszczenie tui od środka nie jest to absolutnie niezbędne, to jednak zachęcamy do czyszczenia tui i usuwania suchych gałązek. To w istocie ważny krok w pielęgnacji rośliny, który pomoże utrzymać ją w zdrowiu i odzyskać jej ubiegłoroczny blask. W przeciwnym wypadku dla rośliny są trudne warunki, osłabiając ją i utrudniając dostęp światła i powietrza do pnia oraz wewnętrznych części gałęzi.</p>
'''

cennik_text = '''
<p>Nie posiadamy ściśle ustalonego cennika. Każde zlecenie musi być wyceniane indywidualnie i to najlepiej po dokładnych oględzinach miejsca planowanych prac. Nie jesteśmy w stanie na podstawie szczątkowych danych, jak na przykład obwodu pnia określić, jaki będzie całkowity koszt usunięcia danego drzewa. Cena zależy zarówno od samej rośliny, jak i najbliższego otoczenia, w którym się znajduje.</p>

<h3 style="margin-top: 2rem; margin-bottom: 1rem;">Przy wycenie bierzemy pod uwagę:</h3>
<p style="margin-bottom: 1rem;"><strong>Wielkość drzewa</strong> – jego wysokość, średnica ma duży wpływ na cenę usługi. Im większe drzewo, tym więcej czasu trzeba poświęcić, by je usunąć, tym większe jest zużycie sprzętu, tym więcej ludzi musi brać udział w pracach. Duże drzewo oznacza dużą ilość urobku, który trzeba następnie przetransportować, posprzątać, wywieść. Nie bez znaczenia jest fakt, że wspinanie się na wysokie drzewa wiąże się z większym ryzykiem, które również musi zostać ujęte w cenie.</p>
<p style="margin-bottom: 1rem;"><strong>Stan zdrowie drzewa</strong> – w przypadku chorych, spróchniałych drzew nie ma często możliwości bezpiecznego wejścia na nie. Trzeba to robić z podnośnika koszowego, co generuje koszty. Problematyczne są drzewa, do których nie ma możliwości dojechania ciężkim sprzętem np. drzewa na cmentarzach. Wycinka jest wtedy czasochłonna , wszystko musi być robione z dużą precyzją i dokładnością, aby nie uszkodzić nic z otoczenia.</p>
<p style="margin-bottom: 1rem;"><strong>Otoczenie drzewa</strong> – jeśli znajduje się ono na otwartej przestrzeni, gdzie bez problemów można je ściąć z gruntu, to cena będzie znacznie niższa, niż w przypadku, gdy jedyną możliwością jest ścinka z wykorzystaniem technik alpinistycznych. Zazwyczaj tradycyjną wycinkę uniemożliwia zbyt mały obszar, na którym można byłoby obalić drzewo, ale także obiekty znajdujące się w bliskiej odległości lub bezpośrednio pod jego koroną, jak np. budynki użytkowe lub mieszkalne, ogrodzenia, itp. Koszt wykonania danej usługi zależy także od tego, czy pod drzewem jest na tyle wolnego miejsca, że można urobek bezpiecznie zrzucać bez wcześniejszego podwieszenia. Gdy nie ma takiej możliwości, niezbędne jest podczepienie oraz ostrożne opuszczenie na linie wszystkich odciętych gałęzi i konarów, co oczywiście w znacznym stopniu wydłuża czas pracy. Najbardziej niebezpieczna i co za tym idzie, podnosząca cenę usługi, jest sytuacji, gdy tuż przy usuwanym drzewie znajdują się linie wysokiego napięcia. Prace takie wiążą się z dużym ryzykiem, dlatego osoba, która będzie je wykonywać musi ukończony specjalistyczny kurs.</p>
<p style="margin-bottom: 1rem;"><strong>Zakres usług</strong> – o tym, jaki będzie koszt wycinki drzewa decyduje także to, jakie dodatkowe czynności miałyby wchodzić w zakres danej usługi. W naszej firmie istnieje możliwość rezerwacji kilku pakietów. Ten najbardziej minimalistyczny i najtańszy zakłada, iż wycinamy dla Państwa drzewo, pień i konary tniemy na nieco mniejsze części, gałęzie zrębkujemy, a cały powstały w ten sposób urobek pozostawiamy na miejscu wykonywanych prac. Większość klientów decyduje się jednak na nieco droższy pakiet, który gwarantuje wywóz drewna, urobku oraz wszystkich zrębków. Oczywiście na życzenie jesteśmy w stanie wykonać także dodatkowe usługi, takie jak plastrowanie czy frezowanie pni, usuwanie korzeni za pomocą minikoparki, itp., co wiąże się z dodatkowym kosztem.</p>
<p><strong>Dojazd</strong> – gdy nie można całym sprzętem bezpośrednio dotrzeć do miejsca, w którym będą prowadzone prace. Przykładowo brama wjazdowa jest zbyt wąska, żeby wjechał samochód, podnośnik, rębak. W takim wypadku cały lekkie wyposażenie oraz urobek pozostały po wycince trzeba transportować fizycznie. Te wszystkie dodatkowe koszty są ujmowane w wycenie.</p>
'''

kontakt_text = '''
<div class="contact-details" style="display: flex; flex-direction: column; gap: 1.5rem;">
    <div class="info-card">
        <div class="info-icon"><i class="fa-solid fa-phone"></i></div>
        <div class="info-content">
            <h4>Telefon</h4>
            <a href="tel:+48783672957">+48 783 672 957</a>
        </div>
    </div>
    <div class="info-card">
        <div class="info-icon"><i class="fa-solid fa-envelope"></i></div>
        <div class="info-content">
            <h4>Email</h4>
            <a href="mailto:palmar.8776@gmail.com">palmar.8776@gmail.com</a>
        </div>
    </div>
    <div class="info-card">
        <div class="info-icon"><i class="fa-regular fa-clock"></i></div>
        <div class="info-content">
            <h4>Godziny pracy</h4>
            <p>Pn - Sb: 8:00 - 18:00</p>
        </div>
    </div>
    <div class="info-card">
        <div class="info-icon"><i class="fa-solid fa-location-dot"></i></div>
        <div class="info-content">
            <h4>Adres</h4>
            <p>Łaguszew 17, 99-414 Kocierzew Południowy</p>
        </div>
    </div>
</div>
'''

realizacje_text = '''
<div class="gallery-grid" id="dynamic-gallery">
    <!-- Dynamic loader z script.js -->
</div>
<div class="lightbox" id="lightbox">
    <div class="lightbox-overlay"></div>
    <button class="lightbox-close" aria-label="Zamknij galerę">&times;</button>
    <button class="lightbox-prev" aria-label="Poprzednie zdjęcie"><i class="fa-solid fa-chevron-left"></i></button>
    <img class="lightbox-img" src="" alt="Powiększone zdjęcie">
    <button class="lightbox-next" aria-label="Następne zdjęcie"><i class="fa-solid fa-chevron-right"></i></button>
</div>
'''


# Make files
with open(os.path.join(base_dir, 'o-nas/index.html'), 'w') as f:
    f.write(apply_template(o_nas_text, "O nas"))

with open(os.path.join(base_dir, 'pielegnacja/index.html'), 'w') as f:
    f.write(apply_template(pielegnacja_text, "Pielęgnacja zieleni"))

with open(os.path.join(base_dir, 'wycinka/index.html'), 'w') as f:
    f.write(apply_template(wycinka_text, "Wycinka drzew"))

with open(os.path.join(base_dir, 'tuje/index.html'), 'w') as f:
    f.write(apply_template(tuje_text, "Tuje"))

with open(os.path.join(base_dir, 'cennik/index.html'), 'w') as f:
    f.write(apply_template(cennik_text, "Cennik"))
    
with open(os.path.join(base_dir, 'kontakt/index.html'), 'w') as f:
    f.write(apply_template(kontakt_text, "Kontakt"))
    
with open(os.path.join(base_dir, 'realizacje/index.html'), 'w') as f:
    f.write(apply_template(realizacje_text, "Realizacje"))

# Update index.html navigation manually using multi_replace tools separately.
print("Subpages generated successfully!")
