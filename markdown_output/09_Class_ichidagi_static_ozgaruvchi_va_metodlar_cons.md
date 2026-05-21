![](https://www.notion.so/icons/luggage-cart_green.svg)

# Class ichidagi static o‘zgaruvchi va metodlar. const metodlar va o‘zgarmas obyektlar.

Ushbu bobda C++ tilining `static` va `const` kalit so'zlari batafsil ko'rib chiqiladi. `static` a'zolar barcha obyektlarga umumiy bo'lgan resurslarni saqlash uchun xizmat qiladi, `const` esa ma'lumotlarning o'zgarmasligini kafolatlaydi va kutilmagan xatolarning oldini oladi.

* * *

## Static tushunchasi — nima va nima uchun?

### 1.1 Muammo: har bir obyektning o'z nusxasi

Odatda, har bir obyekt o'zining alohida maydonlariga ega bo'ladi. Ammo ba'zan barcha obyektlarga umumiy bo'lgan bitta o'zgaruvchi kerak bo'ladi.

**Hayotiy misol:** Universitetdagi talabalar sonini saqlash uchun har bir `Talaba` obyektida alohida hisoblagich tutish mantiqsiz. Bu ma'lumot sinfning o'ziga tegishli — demak, u **static** bo'lishi lozim.

### 1.2 Static o'zgaruvchi xotirada qayerda joylashadi?

C++ dasturi xotirani uchta hududga ajratadi:

**Stack** — lokal o'zgaruvchilar saqlanadi; funksiya tugashi bilan yo'qoladi.

**Heap** — `new` orqali ajratilgan dinamik xotira; dasturchi tomonidan boshqariladi.

**Data Segment** — `static` o'zgaruvchilar aynan shu yerda joylashadi; dastur boshidan oxirigacha yashaydi.

Shu sababli static o'zgaruvchi dastur davomida hech qachon yo'qolmaydi va barcha obyektlar uchun **yagona manzilda** saqlanadi.

### 1.3 Static qachon ishlatiladi?

**Umumiy holat boshqaruvi** — yaratilgan obyektlar soni, umumiy resurslar.

**Singleton namunasi** — dastur davomida faqat bitta nusxada mavjud bo'ladigan sinf.

**Yordamchi funksiyalar** — matematik formulalar, konvertatsiya funksiyalari kabi obyektsiz chaqiriladigan metodlar.

**Sinf darajasidagi konstantalar** — `static const` yoki `static constexpr` yordamida aniqlangan doimiy qiymatlar.

* * *

## Static o'zgaruvchilar

### 2.1 E'lon va ta'rif qoidasi

Static o'zgaruvchi **sinf ichida e 'lon** qilinadi, lekin **sinf tashqarisida ta 'rif** beriladi:
    
    
    class Talaba {
        static int jami;        // e'lon (sinf ichida)
    public:
        Talaba()  { ++jami; }
        ~Talaba() { --jami; }
        static int getJami() { return jami; }
    };
    int Talaba::jami = 0;       // ta'rif (sinf tashqarisida)

**Sababi:** sinf ta'rifi (`.h` faylda) bir nechta joyda `#include` qilinishi mumkin. Agar ta'rif sinf ichida yozilsa, o'zgaruvchi ko'p marta yaratiladi va kompilyatsiya xatoligi yuz beradi.

### 2.2 Amaliy misol: obyekt hisoblagich
    
    
    class Talaba {
        string ism;
        static int jami;
    public:
        Talaba(const string& i) : ism(i) { ++jami; }
        ~Talaba() { --jami; }
        static int getJami() { return jami; }
    };
    int Talaba::jami = 0;
    
    int main() {
        { Talaba a("Alisher"), b("Malika"), c("Jasur");
          cout << "Jami: " << Talaba::getJami() << "\n"; }  // 3
        cout << "Blokdan keyin: " << Talaba::getJami();      // 0
    }

Blok ichida uchta obyekt yaratiladi — hisoblagich 3 ga yetadi. Blok tugagach destruktorlar ishga tushadi va hisoblagich 0 ga qaytadi.

### 2.3 Static o'zgaruvchi qoidalari

**Qoida**| **Izoh**  
---|---  
  
Sinf ichida faqat e'lon| `static int x;` — bu ta'rif emas, shunchaki e'lon  
  
Sinf tashqarisida ta'rif| `int ClassName::x = 0;` — bu majburiy  
  
Dastur davomida yashaydi| Hech qachon yo'q qilinmaydi  
  
`::` orqali kirish| `ClassName::variable` yoki `obj.variable`  
  
`this` ko'rsatkichi yo'q| Static o'zgaruvchi hech qanday obyektga bog'liq emas  
  
* * *

## Static metodlar

### 3.1 Static metod nima?

Static metodlar sinfning o'ziga tegishli bo'lib, hech qanday konkret obyektga bog'lanmaydi. Ularni obyekt yaratmasdan, to'g'ridan-to'g'ri sinf nomi orqali chaqirish mumkin.

Asosiy cheklovlari:

  * `**this**`**ko 'rsatkichi mavjud emas** — metod hech qanday obyektga bog'liq emas.



  * **Oddiy a 'zolarga kira olmaydi** — ular `this` orqali mavjud, `this` esa yo'q.



  * **Faqat static a 'zolar bilan ishlaydi** — static o'zgaruvchilar va boshqa static metodlar.



### 3.2 Static va oddiy metod farqi
    
    
    class Sinf {
        int a = 10;
        static int b;
    public:
        void oddiy()        { cout << a << b; }   // OK: this mavjud
        static void statik() { cout << b; }        // OK: faqat static
        // static ichida a ni o'qib bo'lmaydi — this yo'q!
    };
    int Sinf::b = 5;

### 3.3 Amaliy misol: Singleton namunasi

**Singleton** — dastur davomida faqat bitta nusxada mavjud bo'ladigan obyektlar uchun dizayn namunasi (masalan: konfiguratsiya, log yozuvchisi).
    
    
    class Konfig {
        Konfig() = default;
        static Konfig* misol;
        static string til;
    public:
        static Konfig* getInstance() {
            if (!misol) misol = new Konfig();
            return misol;
        }
        static void setTil(const string& t) { til = t; }
        static string getTil() { return til; }
        static void tozala() { delete misol; misol = nullptr; }
    };
    Konfig* Konfig::misol = nullptr;
    string  Konfig::til    = "uz";
    
    int main() {
        Konfig::setTil("en");
        Konfig* k1 = Konfig::getInstance();
        Konfig* k2 = Konfig::getInstance();
        cout << (k1 == k2 ? "ha" : "yo'q");  // ha — bitta obyekt
        Konfig::tozala();
    }

> `k1 == k2` ifodasi `ha` qaytaradi, chunki ikkala marta ham **bitta** obyekt qaytariladi.

* * *

## const metodlar

### 4.1 const metod nima?

`const` metod — bu sinf obyektini **o 'zgartirmasligini kafolat beruvchi** metod. E'lon oxiriga `const` kalit so'zi qo'yiladi:
    
    
    class Raqam {
        int qiymat;
    public:
        int get() const { return qiymat; }   // faqat o'qiydi — const
        void set(int v) { qiymat = v; }      // o'zgartiradi — const emas
    };

### 4.2 const metodda nima mumkin, nima emas?

**Amal**| **Holati**| **Sababi**  
---|---|---  
  
A'zoni o'qish| ✅ Mumkin| O'zgartirmaydi  
  
A'zoni o'zgartirish| ❌ Mumkin emas| const kafolatini buzadi  
  
Boshqa const metodlarni chaqirish| ✅ Mumkin| Ular ham o'zgartirmaydi  
  
Non-const metodlarni chaqirish| ❌ Mumkin emas| Ular o'zgartirishi mumkin  
  
Static a'zolarni o'zgartirish| ✅ Mumkin| Static a'zolar `this`ga bog'liq emas  
  
mutable a'zolarni o'zgartirish| ✅ Mumkin| mutable — maxsus istisno  
  
### 4.3 Amaliy misol: to'rtburchak sinfi
    
    
    class Tortburchak {
        double eni, boyi;
    public:
        Tortburchak(double e, double b) : eni(e), boyi(b) {}
    
        double yuza()     const { return eni * boyi; }
        double perimetr() const { return 2 * (eni + boyi); }
        double diagonal() const { return sqrt(eni*eni + boyi*boyi); }
        bool kvadratMi()  const { return eni == boyi; }
    
        void kattalashtir(double k) { eni *= k; boyi *= k; }  // non-const
    };
    
    int main() {
        Tortburchak t(5.0, 3.0);
        cout << "Yuza: " << t.yuza() << "\n";         // 15
        t.kattalashtir(2.0);
        cout << "Yangi yuza: " << t.yuza() << "\n";   // 60
    }

* * *

# O'zgarmas (const) obyektlar

### 5.1 const obyekt nima?

`const` bilan yaratilgan obyektni **umuman o 'zgartirib bo'lmaydi**. Bunday obyektda faqat `const` deb belgilangan metodlarni chaqirish mumkin:
    
    
    const Tortburchak t(4.0, 6.0);
    cout << t.yuza();        // ✅ yuza() — const metod
    // t.kattalashtir(2);    // ❌ XATO! non-const metod

### 5.2 const referens parametrlar

Funksiyaga katta obyekt uzatilganda **const referens** ishlatish — professional C++ kodning belgisi:
    
    
    // ❌ Yomon: nusxa oladi — sekin
    void chiqar(Tortburchak t);
    
    // ❌ Yomon: o'zgartirishi mumkin — xavfli
    void chiqar(Tortburchak& t);
    
    // ✅ Yaxshi: tez va xavfsiz
    void chiqar(const Tortburchak& t);

`const referens` = **tezlik** (nusxa yo'q) + **xavfsizlik** (o'zgartirish mumkin emas).

### 5.3 const va non-const versiyalar (overloading)

Bitta metodning ikki versiyasini yozish mumkin — biri `const` obyektlar, biri oddiy obyektlar uchun:
    
    
    class IntArray {
        vector<int> data;
    public:
        IntArray(initializer_list<int> l) : data(l) {}
        int& operator[](int i)             { return data[i]; }  // o'zgartirish
        const int& operator[](int i) const { return data[i]; }  // faqat o'qish
        int size() const { return data.size(); }
    };

Kompilyator obyektning `const` yoki non-const ekaniga qarab tegishli versiyani tanlaydi.

* * *

## mutable kalit so'zi

### 6.1 mutable nima?

`mutable` — `const` metod ichida ham o'zgarishiga ruxsat beriladigan maxsus kalit so'z. U `const` kafolatini butunlay buzmasdan, **kesh va statistika** kabi ichki tafsilotlar uchun istisno yaratadi.

**Misol holat:** murakkab hisob natijasini har safar qayta hisoblash o'rniga, birinchi marta hisoblash va keyingi murojaat uchun saqlash (lazy evaluation) kerak bo'lsa — `mutable` ishlatiladi.

### 6.2 Amaliy misol: kesh bilan hisoblash
    
    
    class Doira {
        double radius;
        mutable bool   hisoblangan = false;
        mutable double kesh = 0.0;
    public:
        Doira(double r) : radius(r) {}
    
        double yuza() const {
            if (!hisoblangan) {
                kesh = M_PI * radius * radius;
                hisoblangan = true;
            }
            return kesh;
        }
    
        void setRadius(double r) {
            radius = r;
            hisoblangan = false;    // eski kesh bekor
        }
    };

`yuza()` birinchi chaqiruvda hisob bajaradi va natijani keshga saqlaydi. Keyingi chaqiruvlarda tayyor natija qaytariladi.

### 6.3 mutable ni qachon ishlatish to'g'ri?

**Holat**| **Maqbulmi?**  
---|---  
  
Kesh (lazy evaluation)| ✅ To'g'ri foydalanish  
  
Hisoblash statistikasi / logging| ✅ To'g'ri foydalanish  
  
Mutex (thread xavfsizligi)| ✅ To'g'ri foydalanish  
  
Asosiy mantiqni o'zgartirish| ❌ Noto'g'ri foydalanish  
  
const kafolatini chetlab o'tish| ❌ Noto'g'ri foydalanish  
  
* * *

## static const va constexpr

### 7.1 Sinf darajasidagi konstantalar

`static const` yoki `static constexpr` — sinfga tegishli doimiy qiymatlarni e'lon qilishning eng samarali usuli:
    
    
    class Matematik {
    public:
        static const int MAKSIMUM = 1000;
        static constexpr double PI = 3.14159265358979;
    
        static double aylanaUzunligi(double r) { return 2.0 * PI * r; }
        static bool chegaradaMi(int x) { return x >= -1000 && x <= MAKSIMUM; }
    };

### 7.2 static const va constexpr farqi

**Xususiyat**| **static const**| **static constexpr**  
---|---|---  
  
Hisoblash vaqti| Runtime yoki compile-time| Faqat compile-time  
  
Tezlik| Biroz sekinroq| Eng tez (nol overhead)  
  
Array o'lchami sifatida| Cheklangan| ✅ Doim mumkin  
  
Tavsiya (C++11+)| Eski kod uchun| ✅ Zamonaviy uslub  
  
* * *

## Tez-tez uchraydigan xatolar

### 8.1 Static a'zoni sinf ichida ta'riflash
    
    
    // ❌ XATO
    class Sinf { static int x = 0; };       // int uchun sinf ichida ta'rif bermaydi
    
    // ✅ TO'G'RI
    class Sinf {
        static int x;                        // faqat e'lon
        static const int Y = 5;             // butun const — istisno
        static constexpr double PI = 3.14;  // constexpr — doim mumkin
    };
    int Sinf::x = 0;                        // ta'rif tashqarida

### 8.2 Static metoddan this ishlatishga urinish
    
    
    class Sinf {
        int a = 10;
        static int b;
    public:
        static void xato() {
            // cout << a;   // XATO: this kerak
            cout << b;      // OK: static a'zo
        }
    };

### 8.3 const metoddan non-const metod chaqirish
    
    
    class Sinf {
        int x;
    public:
        void yangilaX()          { x = 0; }
        void const_metod() const {
            // yangilaX();  // XATO: x ni o'zgartirishi mumkin
        }
    };

### 8.4 Non-const metodni const obyektdan chaqirish
    
    
    const Tortburchak t(4.0, 6.0);
    t.yuza();            // ✅ const metod
    // t.kattalashtir(2); // ❌ non-const metod

* * *

# Mashqlar

  * 📝 Mashq 1 (Oson): Hisoblagich sinfi

`jami_nusxalar` static o'zgaruvchisini yarating. Konstruktorda oshiring, destruktorda kamaytiring:
        
        class Hisoblagich {
            static int jami_nusxalar;
            int qiymat;
        public:
            Hisoblagich();
            ~Hisoblagich();
            void oshir();
            int get()     const;
            static int getJami();
        };




  * 📝 Mashq 2 (O'rta): Matritsa sinfi

`const` metodlar bilan 2D matritsa sinfi yozing:
        
        class Matritsa {
            vector<vector<double>> data;
            int q, u;
        public:
            Matritsa(int q, int u);
            double get(int i, int j)  const;
            void   set(int i, int j, double v);
            Matritsa qoshish(const Matritsa& b) const;
            double izKoz()  const;
            void   chiqar() const;
        };




  * 📝 Mashq 3 (Qiyin): Kesh bilan veb-sahifa yuklovchi

`static` va `mutable` ni birgalikda qo'llab, kesh mexanizmini amalga oshiring:
        
        class SahifaYuklovchi {
            static int jami_yuklamalar;
            mutable unordered_map<string,string> kesh;
            mutable int kesh_yutuqlari = 0;
        public:
            string yukla(const string& url) const;
            static int getJami();
            double getSamaradorlik() const;
        };



