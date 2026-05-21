![](https://www.notion.so/icons/window_green.svg)

# Obyektga yo‘naltirilgan dasturlash tushunchasi. public, private modifikatorlari. Konstruktor va destruktor. 

## Obyektga Yo'naltirilgan Dasturlash (OOP) falsafasi va asosiy tushunchalar

### 1.1. OOP nima va u nima uchun kerak?

Dasturlashni o'rganishni boshlaganingizda, odatda kodni yuqoridan pastga qarab qadamma-qadam bajariladigan buyruqlar ketma-ketligi sifatida yozasiz. Bunga **Protsedurali dasturlash** deyiladi. Protsedurali yondashuvda asosiy e'tibor funksiyalarga (harakatlarga) qaratiladi, ma'lumotlar (o'zgaruvchilar) esa bu funksiyalardan alohida yashaydi.

Kichik dasturlar uchun bu juda yaxshi usul. Ammo dastur kattalashgani sari (masalan, yuzlab fayllar va minglab qator kodlardan iborat loyihalarda) ma'lumotlar va funksiyalarni alohida boshqarish qiyinlashib ketadi. Xatolar ko'payadi, kodni o'zgartirish esa azobga aylanadi.

Aynan shu muammoni hal qilish uchun **Obyektga Yo 'naltirilgan Dasturlash (Object-Oriented Programming - OOP)** yuzaga kelgan. OOP — bu shunchaki yangi kod yozish usuli emas, balki muammoga butunlay yangicha qarash falsafasidir.

**Protsedurali dasturlashdan asosiy farqi:**

  * **Protsedurali dasturlashda:** "Dastur nima ish qilishi kerak?" degan savol birinchi o'rinda turadi.



  * **OOP da:** "Dastur qanday obyektlar ustida ishlaydi va ular bir-biri bilan qanday aloqa qiladi?" degan savol muhimroq.



OOP da biz ma'lumotlar (xususiyatlar) va shu ma'lumotlar bilan ishlaydigan funksiyalarni (xatti-harakatlarni) bitta "quti" ichiga joylaymiz. Bu quti **Obyekt** deb ataladi. Zamonaviy dasturlashda (o'yinlar yaratish, yirik veb-tizimlar, mobil ilovalar) OOP eng asosiy standart hisoblanadi, chunki u kodni tartibli saqlash, qayta ishlatish va jamoa bo'lib ishlash imkonini beradi.

### 1.2. Sinf (Class) va Obyekt (Object) tushunchalari

OOP ning yuragi — bu Sinf va Obyekt tushunchalaridir. Ularning farqini tushunish OOP ni o'zlashtirishning eng muhim qadami hisoblanadi.

**Sinf (Class) — bu Qolip (Chizma)**  
Tasavvur qiling, siz avtomobil zavodida muhandissiz. Avtomobilni yaratishdan oldin, uning chizmasini chizasiz. Chizmada mashinaning rangi qanday bo'lishi mumkinligi, motor hajmi, shuningdek, uning yurishi yoki to'xtashi kabi xususiyatlari yozilgan bo'ladi.

  * Sinf bu — xuddi shu chizma yoki qolip.



  * Sinf xotiradan (RAM) joy egallamaydi (chunki u faqat qog'ozdagi reja).



  * Sinf o'zida ikkita narsani saqlaydi: **Atributlar** (ma'lumotlar/o'zgaruvchilar) va **Metodlar** (funksiyalar/harakatlar).



**Obyekt (Object) — bu nusxa (haqiqiy mahsulot)**  
Endi o'sha chizma asosida zavoddan haqiqiy mashinalar ishlab chiqarishni boshlaymiz. Biri qizil Tracker, ikkinchisi oq Cobalt bo'lishi mumkin. Chizma bitta, lekin undan chiqqan mashinalar ko'p va har xil.

  * Obyekt — bu sinf asosida yaratilgan haqiqiy nusxa.



  * Obyekt kompyuter xotirasidan aniq joy egallaydi.



  * Dastur ishlashi davomida biz asosan sinflar bilan emas, obyektlar bilan ishlaymiz.



Sinfni aniqlash uchun `class` kalit so‘zidan foydalaniladi va undan keyin sinf nomi yoziladi:
    
    
    class sinf_nomi
    {
    // sinf komponentlari
    };

Sinf nomidan keyin jingalak qavslar ichida sinf komponentlari joylashadi. E’tibor berish kerakki, yopuvchi jingalak qavsdan keyin **nuqta-vergul (**`**;**`**) qo‘yiladi**.

Masalan, eng sodda sinfni aniqlaymiz:
    
    
    class Person
    {
    
    };
    
    int main()
    {
        Person person;
    }

### 1.3. Sinf a'zolari: atributlar va metodlar

Har qanday sinf o'z ichida ikkita asosiy qismni birlashtiradi. Bular obyektning qanday tuzilganligini va nima qila olishini belgilab beradi.

**1\. Atributlar (o 'zgaruvchilar)**.  
Atributlar — bu obyektning xususiyatlari yoki holatini bildiruvchi ma'lumotlar. Ular oddiy o'zgaruvchilarga o'xshaydi, lekin faqat shu sinf ichida yashaydi. Masalan, C++ da mashina obyekti uchun atributlar uning rangi, rusumi yoki yoqilg'i miqdori bo'lishi mumkin. Dasturlashda bularni ma'lumotlar a'zolari deb ham ataymiz.

**2\. Metodlar (funksiyalar)**.  
Metodlar — bu obyekt bajara oladigan xatti-harakatlar yoki amallar. Ular ham oddiy funksiya, faqat sinf ichida yoziladi va o'sha sinfning atributlari bilan to'g'ridan-to'g'ri ishlay oladi. Masalan, mashina obyekti uchun yurish yoki to'xtash kabi metodlar bo'lishi mumkin. C++ tilida bu funksiyalar sinf a'zosi bo'lgan funksiyalar deb yuritiladi.

### C++ da sinf va obyekt yaratish (sodda misol)

Keling, yuqoridagi nazariyani talabalar ro'yxatini yurituvchi dastur misolida ko'rib chiqamiz. Buning uchun `Talaba` nomli sinf yaratamiz.
    
    
    #include <iostream>
    #include <string>
    
    using namespace std;
    
    // 1. Sinf (Qolip) yaratish
    class Talaba {
    public: // Ruxsat berish modifikatori (hamma joydan murojaat qilish mumkin)
        
        // Atributlar (Obyektning xususiyatlari)
        string ism;
        int yosh;
        double ball;
    
        // Metodlar (Obyektning xatti-harakatlari)
        void salomlashish() {
            cout << "Salom, mening ismim " << ism << " va men " << yosh << " yoshdaman." << endl;
        }
    };
    
    int main() {
        // 2. Obyekt yaratish (Nusxa olish)
        Talaba talaba1; 
        
        // Obyektning xususiyatlariga qiymat berish
        talaba1.ism = "Aziz";
        talaba1.yosh = 20;
        talaba1.ball = 85.5;
    
        // Yana bir obyekt yaratish
        Talaba talaba2;
        talaba2.ism = "Malika";
        talaba2.yosh = 19;
        talaba2.ball = 90.0;
    
        // Obyektlarning metodlarini chaqirish
        talaba1.salomlashish(); // Natija: Salom, mening ismim Aziz va men 20 yoshdaman.
        talaba2.salomlashish(); // Natija: Salom, mening ismim Malika va men 19 yoshdaman.
    
        return 0;
    }

**Koddagi muhim izohlar:**

  * `class` kalit so'zi yordamida sinf e'lon qilinadi.



  * Sinf tanasi yopilgandan keyin nuqtali vergul (`;`) qo'yilishi shart. Bu C++ da ko'p uchraydigan xatolardan biridir.



  * Obyektning ma'lumotlariga yoki funksiyalariga murojaat qilish uchun nuqta (`.`) operatoridan foydalanamiz (masalan, `talaba1.ism`).



### 1.4. Ma'lumotlarni himoyalash (Inkapsulyatsiyaga qisqacha nazar)

Yuqoridagi misolda biz `public:` degan yozuvdan foydalandik. Bu degani, obyektdagi ma'lumotlarni (masalan ism yoki yoshni) dasturning istalgan joyidan turib to'g'ridan-to'g'ri o'zgartirish mumkin.

Lekin real dasturlarda bu xavfli! Kimdir xatolik bilan `talaba1.yosh = -5;` deb manfiy yosh kiritib qo'yishi mumkin. Bunday mantiqiy xatolarning oldini olish uchun OOP da **Inkapsulyatsiya** tushunchasi mavjud. Uning yordamida biz ma'lumotlarni yashirib qo'yamiz (`private`) va ularga faqat maxsus funksiyalar (Getter va Setter'lar) orqaligina xavfsiz murojaat qilishga ruxsat beramiz. Bu haqida alohida bobda batafsil to'xtalib o'tamiz, hozircha esa asosiy e'tiborni obyektlar qanday ishlashiga qaratamiz.

## Obyektning hayot sikli: Konstruktor, Destruktor va `this` ko'rsatkichi

Oldingi bobda biz obyektni qanday yaratishni o'rgandik. Lekin tasavvur qiling, zavoddan yangi mashina chiqdi. Uni haydashdan oldin unga raqam taqish, rangini belgilash va motoriga moy quyish kerak. Bularni zavodning o'zidayoq, mashina "tug'ilgan" zahoti qilish ancha qulay emasmi?

OOP da bu jarayon **Konstruktorlar** yordamida amalga oshiriladi. Har bir obyektning o'z yashash davri (hayot sikli) bor: u tug'iladi (xotiradan joy oladi) va dastur ishlashni to'xtatganda o'ladi (xotiradan o'chiriladi).

### 2.1. Konstruktor nima va u oddiy funksiyadan qanday farq qiladi?

**Konstruktor** — bu obyekt yaratilayotgan vaqtda avtomatik ravishda ishga tushadigan va obyektning boshlang'ich holatini sozlab beradigan maxsus funksiyadir.

O'rganuvchilar ko'pincha "Nima uchun oddiy funksiya bilan ham qiymat bersa bo'ladi-ku?" deb so'rashadi. Keling, farqlarni jadval ko'rinishida ko'ramiz:

**Xususiyat**| **Konstruktor**| **Oddiy funksiya (Metod)**  
---|---|---  
  
**Nomi**|  Har doim **klass nomi** bilan bir xil bo'ladi.| Ixtiyoriy nom berish mumkin (`print`, `calculate`).  
  
**Qaytaruvchi qiymati**|  Hech qanday qiymat qaytarmaydi (hatto `void` ham yozilmaydi).| Albatta turi bo'lishi kerak (`int`, `void`, `double`).  
  
**Chaqirilishi**|  Obyekt yaratilgan zahoti **avtomatik** chaqiriladi.| Obyekt nomi orqali **qo 'lda** chaqiriladi (`obj.func()`).  
  
**Maqsadi**|  Obyektni initsializatsiya qilish (tayyorlash).| Ma'lum bir amalni bajarish.  
  
**Kod misolida tushuntirish.**

Keling, oddiy funksiya va konstruktorni solishtiramiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Robot {
    public:
        string name;
    
        // 1. KONSTRUKTOR
        // Nomi klass bilan bir xil, qaytaruvchi turi yo'q
        Robot() {
            name = "Noma'lum Robot";
            cout << "Konstruktor ishladi! Robot yaratildi." << endl;
        }
    
        // 2. ODDIY FUNKSIYA
        void sayHello() {
            cout << "Salom, mening ismim " << name << endl;
        }
    };
    
    int main() {
        // Obyekt yaratilgan zahoti konstruktor o'zi ishga tushadi
        Robot bot1; 
    
        // Oddiy funksiyani esa o'zimiz chaqirishimiz shart
        bot1.sayHello(); 
    
        return 0;
    }

💡

Konstruktor — bu obyektning "tug'ilish" jarayoni. Inson tug'ilganda unga ism berilishi kabi, obyekt yaratilganda unga boshlang'ich ma'lumotlarni berish konstruktorning vazifasidir.

### 2.2. Default (standart) konstruktor nima va u qachon avtomatik yaratiladi?

**Default konstruktor** — bu hech qanday argument (parametr) qabul qilmaydigan konstruktordir. Uning asosiy vazifasi obyektni "shunchaki" yaratishdir.

C++ ning o'ziga xos qoidasi bor: Agar siz klass ichida **umuman konstruktor yozmasangiz** , kompilyator siz uchun orqa fonda bitta bo'sh va ko'rinmas konstruktor yaratib beradi.

Agar siz klass ichida **o 'zingizning birorta konstruktoringizni** (masalan, parametr qabul qiladigan konstruktor) yozsangiz, C++: _" Ha, sen o'zing boshqarishni boshlading, endi men senga yordam bermayman"_, — deydi va haligi avtomatik yaratilgan standart konstruktorni **o 'chirib tashlaydi**.

**Keling, xato misolida ko 'ramiz:**
    
    
    class Telefon {
    public:
        string model;
    
        // Biz o'zimiz parametrli konstruktor yozdik
        Telefon(string m) {
            model = m;
        }
    };
    
    int main() {
        Telefon t1("iPhone 15"); // Bu ishlaydi!
        
         Telefon t2; // XATO:
        // Bu ishlamaydi! Chunki biz konstruktor yozganimiz zahoti, 
        // argumentlarsiz ishlaydigan standart konstruktor yo'qolib qoldi.
    }

### Agar bizga ikkalasi ham kerak bo'lsa-chi?

Agar biz ham parametrli (`iPhone 15` bilan yaratish), ham oddiy (`t2` kabi bo'sh yaratish) usuldan foydalanmoqchi bo'lsak, ikkala konstruktorni ham o'zimiz yozishimiz kerak:
    
    
    class Telefon {
    public:
        string model;
    
        // 1. O'zimiz yozgan standart konstruktor
        Telefon() {
            model = "Noma'lum";
        }
    
        // 2. Parametrli konstruktor
        Telefon(string m) {
            model = m;
        }
    };

💡

  * **Hech narsa yozmasangiz:** C++ standart konstruktorni o'zi yaratadi.



  * **Bitta bo 'lsa ham parametrli konstruktor yozsangiz:** C++ "sehrli yordamchi"ni olib qo'yadi.



  * **Oqibati:** Agar parametrli konstruktor yozgan bo'lsangiz-u, lekin obyektni bo'sh yaratmoqchi bo'lsangiz (`Telefon t2;`), xatolik yuz beradi.



### 2.3. Constructor Overloading — konstruktorlarni qayta yuklash

Bitta klass ichida nomi bir xil (klass nomi bilan bir xil), lekin qabul qiladigan ma'lumotlari (parametrlari) soni yoki turi har xil bo'lgan bir nechta konstruktor yozishga **konstruktorlarni qayta yuklash** deyiladi.

**Nima uchun bu foydali? (Hayotiy misol)**

Tasavvur qiling, siz biror saytdan ro'yxatdan o'tyapsiz.

  * **1-holat:** Siz barcha ma'lumotlarni (ism, familiya, telefon) to'liq kiritasiz.



  * **2-holat:** Siz faqat ismingizni kiritasiz, qolganini keyin to'ldirmoqchisiz.



  * **3-holat:** Siz "Google orqali kirish"ni bosasiz va tizim sizga vaqtincha "Mehmon" deb nom beradi.



Agar dasturchi har bir holat uchun alohida konstruktor yozgan bo'lsa, obyektni xohlagan usulda yaratish mumkin bo'ladi.

### Kod misolida ko'ramiz

Keling, `Avtomobil` klassini yaratamiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Avtomobil {
    public:
        string model;
        int yil;
    
        // 1-konstruktor: Hech qanday ma'lumot berilmasa ishlaydi
        Avtomobil() {
            model = "Noma'lum model";
            yil = 2024;
        }
    
        // 2-konstruktor: Faqat model berilsa ishlaydi
        Avtomobil(string m) {
            model = m;
            yil = 2024;
        }
    
        // 3-konstruktor: Ham model, ham yil berilsa ishlaydi
        Avtomobil(string m, int y) {
            model = m;
            yil = y;
        }
    };
    
    int main() {
        Avtomobil moshina1;              // 1-konstruktor ishladi
        Avtomobil moshina2("Tesla");     // 2-konstruktor ishladi
        Avtomobil moshina3("BMW", 2022); // 3-konstruktor ishladi
    
        return 0;
    }

💡

  * **Moslashuvchanlik:** Obyektni har xil vaziyatlarda yaratish imkonini beradi.



  * **Qoida:** Konstruktorlar bir-biridan parametrlari **soni** yoki **turi** bilan farq qilishi shart. Masalan, ikkita `Avtomobil(string m)` yozib bo'lmaydi, chunki kompyuter qaysi birini ishlatishni bilmay qoladi.



### 2.4. Initializer list (initsializatsiya ro'yxati)

Oddiy usulda biz konstruktor qavslari ichida `{ }` amallarni bajaramiz. **Initializer listda** esa qavsdan oldin `:` (ikki nuqta) qo'yiladi va o'zgaruvchilar ro'yxati keltiriladi.

**Taqqoslash:**

  * **Oddiy usul (Assignment):**
        
        Student(string n, int a) {
            name = n;
            age = a;
        }




  * **Initializer list usuli:**
        
        Student(string n, int a) : name(n), age(a) {
            // Konstruktor tanasi bo'sh qolishi mumkin
        }




### Nima uchun bu usul yaxshiroq? (Afzalliklari)

  1. **Tezlik va samaradorlik:**

     * **Oddiy usulda:** Avval o'zgaruvchi yaratiladi (default qiymat bilan), keyin unga yangi qiymat yuklanadi (bu ikki bosqichli ish).

     * **Initializer listda:** O'zgaruvchi yaratilayotgan vaqtning o'zidayoq unga qiymat beriladi (bir bosqichli ish). Bu ayniqsa katta hajmdagi ma'lumotlar bilan ishlaganda dasturni tezlashtiradi.




  2. `**const**`**va**`**reference**`**( &) o'zgaruvchilar:**



C++ da `const` (o'zgarmas) yoki reference turidagi o'zgaruvchilarni yaratgandan keyin ularga qiymat berib bo'lmaydi. Ularni **faqat** yaratilayotgan vaqtda (ya'ni Initializer list orqali) initsializatsiya qilish shart.
    
    
    class MyClass {
        const int id;
    public:
        // BU TO'G'RI:
        MyClass(int i) : id(i) {} 
    
        /* BU XATO:
        MyClass(int i) {
            id = i; // Xatolik! const o'zgaruvchini o'zgartirib bo'lmaydi.
        } */
    };

  3. **Ota klass konstruktorlarini chaqirish:**



Keyinchalik "Merosxo'rlik" (Inheritance) mavzusini o'rganganingizda, ota klass konstruktoriga ma'lumot yuborish uchun faqat shu usuldan foydalanasiz.

💡

**Initializer list** — bu o'zgaruvchilarni "tug'ilmasidan oldin" kiyintirishga o'xshaydi. Oddiy usul esa "tug'ilgandan keyin" kiyintirishdir. C++ da har doim birinchi usul (Initializer list) tavsiya etiladi.

### 2.5. `this` ko'rsatkichi ("Men o'zim")

Yuqoridagi parametrli konstruktorda e'tibor bersangiz, parametr nomlarini `yangiIsm`, `yangiYosh` deb oldik. Lekin haqiqiy loyihalarda parametr nomi va atribut nomi bir xil bo'lishi kodni o'qishni osonlashtiradi. Ammo, quyidagicha yozsak kompyuter chalg'ib qoladi:

`ism = ism;` // Qaysi biri sinfga tegishli, qaysi biri parametrga?

Shu yerda sahnaga `**this**`**ko 'rsatkichi** chiqadi. `this` ingliz tilidan tarjima qilganda "bu" degan ma'noni anglatadi. Dasturlashda esa `this` — **obyektning o 'z-o'ziga murojaat qilish usuli.** `this->ism` yozuvi orqali biz kompyuterga: _" Menga tashqaridan kelgan parametrni emas, aynan shu obyektning o'ziga tegishli bo'lgan ismni ber"_, degan bo'lamiz.
    
    
    // this yordamida yozilgan professional parametrli konstruktor
        Talaba(string ism, int yosh) {
            this->ism = ism;   // this->ism bu obyektning atributi
            this->yosh = yosh;
        

### 2.6. Destruktor (obyektning o'lishi)

Agar konstruktor obyekt tug'ilganda ishlasa, **Destruktor** obyekt o'z ishini tugatib, xotiradan o'chib ketayotganda ishlaydigan eng oxirgi funksiyadir.

**Destruktorning qoidalari:**

  1. Nomi sinf nomi bilan bir xil bo'ladi, faqat oldiga tilda (`~`) belgisi qo'yiladi.



  2. Parametr qabul qilmaydi va qiymat qaytarmaydi.



  3. Sinfda faqat bitta destruktor bo'lishi mumkin.



Hozirgi bosqichda yozayotgan sodda dasturlarimizda destruktorning o'rni unchalik bilinmaydi. Ammo kelajakda kompyuterning operativ xotirasi (`new` va `delete` operatorlari orqali) bilan dinamik ishlaganingizda, obyekt "o'layotganda" u egallab turgan xotirani tozalab ketish uchun destruktor suv va havodek zarur bo'ladi.

### 2.7. Umumiy amaliy mashq: 

Keling, o'rganganlarimizni bitta to'liq va ixcham kodda birlashtiramiz
    
    
    #include <iostream>
    #include <string>
    
    using namespace std;
    
    class Mashina {
    public:
        string rusumi;
        int yili;
    
        // Parametrli Konstruktor (this ko'rsatkichi bilan)
        Mashina(string rusumi, int yili) {
            this->rusumi = rusumi;
            this->yili = yili;
            cout << "[+] " << this->rusumi << " obyekti yaratildi ." << endl;
        }
    
        // Obyektning xatti-harakati (Metod)
        void malumot() {
            cout << "Mashina: " << rusumi << ", Ishlab chiqarilgan yili: " << yili << endl;
        }
    
        // Destruktor
        ~Mashina() {
            cout << "[-] " << rusumi << " obyekti o'chirildi (Xotira tozalandi)." << endl;
        }
    };
    
    int main() {
        cout << "--- Dastur boshlandi ---" << endl;
        
        // Blok ichida obyekt yaratamiz, blok tugashi bilan u o'chib ketadi
        {
            Mashina m1("Malibu", 2023);
            m1.malumot();
        } // Shu yerda m1 o'z umrini tugatadi va Destruktor avtomatik chaqiriladi
    
        cout << "--- Dastur tugadi ---" << endl;
        return 0;
    }
