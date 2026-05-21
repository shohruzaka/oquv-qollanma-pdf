![](https://www.notion.so/icons/gears_green.svg)

# Merosxo‘rlik tushunchasi. Kodni qayta ishlatish (Reusability).

## Merosxo'rlik tushunchasi

C++ dasturlash tilida **merosxo 'rlik (inheritance)** — bu **bir klassning boshqa klassning xususiyatlari va metodlarini o 'zlashtirishi** imkonini beradigan mexanizm hisoblanadi. OOP (Object Oriented Programming) ning asosiy tamoyillaridan biri bo'lib, u **kodni qayta ishlatish (code reuse)** va **klasslar o 'rtasida ierarxiya yaratish** imkonini beradi.

Oddiy qilib aytganda, yangi klass yaratishda hamma narsani boshidan yozish shart emas. Agar oldindan yaratilgan klass sizga kerakli funksionallikning bir qismini allaqachon bajarayotgan bo'lsa, yangi klass o'sha klassdan **meros olishi** mumkin.

Bu jarayonda ikki asosiy tushuncha mavjud:

  * **Base class (bazaviy klass)** — xususiyatlari meros qilib olinadigan klass



  * **Derived class (hosila klass)** — bazaviy klassdan meros oladigan klass



Hosila klass bazaviy klassdagi **o 'zgaruvchilarni (fields)** va **metodlarni (functions)** ishlata oladi.

### 1.1. U dasturlashdagi qanday asosiy muammolarni hal qiladi?

  1. **Kodni qayta ishlatish (Code Reusability):** Dasturlashda ko'pincha turli xil ob'yektlar o'xshash xususiyatlarga ega bo'ladi. Har bir ob'yekt uchun bir xil kodni qayta-qayta yozavermaslik uchun, umumiy xususiyatlar bitta asosiy sinfga jamlanadi. Boshqa sinflar esa shu kodni shunchaki "meros qilib" oladi.



  2. **Kod takrorlanishining oldini olish (DRY - Don 't Repeat Yourself):** Agar kod takrorlansa va kelajakda o'zgartirish kiritish kerak bo'lsa, uni har bir joyda alohida tahrirlab chiqishga to'g'ri keladi. Merosxo'rlikda esa faqat asosiy sinfdagi kodni o'zgartirish kifoya qiladi, bu esa xatolar (bug) kelib chiqish ehtimolini kamaytiradi.



  3. **Mantiqiy iyerarxiya va tartib:** Dastur arxitekturasini real hayotdagi ob'yektlar munosabatiga moslashtirishga yordam beradi. Ya'ni mantiqiy "is-a" (bu - shunday) munosabatini quradi. Masalan, "Mashina - bu Transport vositasi".



### 1.2. Asosiy sinf va Hosila sinf

OOP da sinflar iyerarxiyasi daraxtsimon tuzilmani tashkil qiladi. Bu tuzilmada sinflar asosan ikki turga bo'linadi:

**1\. Asosiy sinf (Base yoki Parent class):**

  * **Vazifasi:** Bir nechta boshqa sinflar uchun umumiy bo'lgan xususiyat (o'zgaruvchilar) va xatti-harakatlarni (metodlar) o'zida jamlagan "shablon" hisoblanadi.



  * **Xususiyati:** Asosiy sinf o'zidan qaysi sinflar meros olayotganini (ya'ni o'zining "farzandlarini") umuman bilmaydi. U ko'proq mavhum va umumiy tushunchani anglatadi.



**2\. Hosila sinf (Derived yoki Child class):**

  * **Vazifasi:** Asosiy sinfning barcha ruxsat etilgan xususiyat va metodlarini tayyor holda oladi hamda o'zining ustiga qo'shimcha, o'ziga xos bo'lgan yangi xususiyatlarni qo'shadi.



  * **Xususiyati:** Hosila sinf o'zining asosiy (ota) sinfini aniq biladi. U umumiy tushunchaning xususiylashtirilgan, aniqroq ko'rinishi hisoblanadi.



* * *

## C++ da merosxo'rlik sintaksisi

C++ da merosxo'rlik quyidagi sintaksis orqali yoziladi:
    
    
    class DerivedClass : access_modifier BaseClass
    {
    };

Bu yerda:

  * **DerivedClass** — hosila klass



  * **BaseClass** — bazaviy klass



  * **access_modifier** — meros turi (`public`, `protected`, `private`)



### 2.1. Amaliy misol

Tasavvur qiling, sizda `Inson` va `Talaba` sinflari bor. Har bir talaba baribir inson hisoblanadi (is-a munosabati). Demak, `Talaba` sinfi `Inson` sinfidan meros olishi mantiqan to'g'ri.
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    // Asosiy (Base) sinf
    class Inson {
    public:
        string ism;
        int yosh;
    
        void malumotKorsat() {
            cout << "Ismi: " << ism << ", Yoshi: " << yosh << endl;
        }
    };
    
    // Hosila (Derived) sinf - Inson sinfidan meros olyapti
    class Talaba : public Inson {
    public:
        string universitetNomi;
    
        void oqishJoyi() {
            cout << ism << " " << universitetNomi << " da o'qiydi." << endl;
        }
    };
    
    int main() {
        Talaba talaba1;
        // 'ism' va 'yosh' Inson sinfidan meros bo'lib o'tdi
        talaba1.ism = "Aziz"; 
        talaba1.yosh = 20;
        talaba1.universitetNomi = "TATU";
    
        // Meros olingan metodni chaqirish
        talaba1.malumotKorsat(); 
        
        // O'zining metodini chaqirish
        talaba1.oqishJoyi();     
    
        return 0;
    }

Yuqoridagi misolda `Talaba` sinfi ichida `ism`, `yosh` o'zgaruvchilarini yoki `malumotKorsat()` metodini qaytadan yozib o'tirmadik. Biz ularni shunchaki `Inson` sinfidan meros qilib oldik va faqat talabaga xos bo'lgan `universitetNomi` degan yangi xususiyat qo'shdik.

* * *

## Ruxsat berish darajalari (Access Modifiers) va meros olish turlari

Bu mavzuni to'liq tushunish uchun avvalo sinf a'zolarining (o'zgaruvchi va metodlarning) ruxsat darajalarini, so'ngra **meros olish turini** (Inheritance mode) farqlash kerak.

### 3.1. Sinf a'zolarining ruxsat darajalari

Asosiy sinf ichida ma'lumotlar 3 xil qutida saqlanishi mumkin:

  * `**public**`**(Ochiq):** Bu a'zolarga hamma joydan (sinf ichidan, hosila sinfdan va `main` funksiyasidan) to'g'ridan-to'g'ri murojaat qilish mumkin.



  * `**private**`**(Yopiq):** Faqat va faqat o'sha sinfning o'z ichidan murojaat qilish mumkin. **Eng muhim qoida:** Hosila sinf asosiy sinfning `private` a'zolarini o'zlashtiradi, lekin ularga _to 'g'ridan-to'g'ri murojaat qila olmaydi_. Ular faqat asosiy sinfning `public` yoki `protected` metodlari orqali boshqariladi.



  * `**protected**`**(Himoyalangan):** Bu maxsus merosxo'rlik uchun yaratilgan daraja. U tashqaridan (masalan, `main` dan) xuddi `private` kabi yopiq bo'ladi. Ammo **hosila sinflar ichidan** unga bemalol murojaat qilish ruxsat etiladi.



### 3.2. Meros olish turlari (Inheritance Mode)

Hosila sinf asosiy sinfdan meros olayotganda, qaysi yo'l bilan meros olishini ko'rsatadi (masalan, `class Hosila : public Asosiy`). Bu asosiy sinfdan kelayotgan a'zolarning hosila sinfda qanday maqomga ega bo'lishini belgilab beradi.

Quyidagi jadval orqali bu jarayonni oson vizualizatsiya qilish mumkin:

**Asosiy sinfdagi a 'zo**| `**public**`**meros olinganda**| `**protected**`**meros olinganda**| `**private**`**meros olinganda**  
---|---|---|---  
  
`**public**` a'zolar| `public` bo'lib qoladi| `protected` ga aylanadi| `private` ga aylanadi  
  
`**protected**` a'zolar| `protected` bo'lib qoladi| `protected` bo'lib qoladi| `private` ga aylanadi  
  
`**private**` a'zolar| Murojaat qilib bo'lmaydi| Murojaat qilib bo'lmaydi| Murojaat qilib bo'lmaydi  
  
💡

Eslatma: Dasturlash amaliyotida 95% hollarda `**public**` meros olish turidan foydalaniladi, chunki **" … is a …"** munosabatini faqat shu tur to'liq ifodalay oladi.

### 3.3. Amaliy kod misoli (`protected` qanday ishlaydi?)
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Shaxs {
    private:
        string maxfiyParol; // Hosila sinf bunga to'g'ridan-to'g'ri kira OLMAYDI
        
    protected:
        int yosh; // Hosila sinf kira oladi, lekin main() kira olmaydi
        
    public:
        string ism; // Hamma kira oladi
        
        void parolOrnat(string p) {
            maxfiyParol = p; // private a'zoga faqat o'zining metodi orqali kiriladi
        }
    };
    
    // public usulida meros olish
    class Oqituvchi : public Shaxs {
    public:
        void malumotKirit() {
            ism = "Alisher";   // Ruxsat bor (public)
            yosh = 35;         // Ruxsat bor (protected)
            
            // maxfiyParol = "12345"; // XATO! private a'zoga to'g'ridan-to'g'ri ruxsat yo'q
            parolOrnat("12345");      // TO'G'RI! public metod orqali qiymat berish
        }
        
        void korsatish() {
            cout << "Ism: " << ism << ", Yosh: " << yosh << endl;
        }
    };
    
    int main() {
        Oqituvchi ustoz;
        ustoz.ism = "Vali"; // TO'G'RI: public
        
        // ustoz.yosh = 40; // XATO: protected a'zoga tashqaridan (main) kirib bo'lmaydi
        
        ustoz.malumotKirit();
        ustoz.korsatish();
    
        return 0;
    }
    
    

**Xulosa qilib aytganda:** Agar biror ma'lumot tashqi dunyodan yopiq bo'lishini, lekin kelajakda undan meros oladigan sinflar uchun ochiq bo'lishini xohlasangiz, uni `**protected**` qilasiz.

* * *

## Konstruktor va Destruktorlarning ishlash ketma-ketligi

Merosxo'rlik zanjirida ob'yekt yaratilganda va dastur yakunlanib ob'yekt xotiradan o'chirilayotganda, konstruktor va destruktorlar qat'iy bir qonuniyat asosida ishlaydi.

Buni bino qurish va uni buzish jarayoniga o'xshatish mumkin: binoni qurishda avval poydevor (Asosiy sinf) quyiladi, keyin ustki qavatlar (Hosila sinf) quriladi. Binoni buzishda esa avval ustki qavatlar (Hosila sinf) buziladi, eng oxirida poydevor (Asosiy sinf) buziladi.

### 4.1. Konstruktorlarning ishlash tartibi (Yuqoridan pastga)

Hosila sinfdan ob'yekt yaratganingizda, avvalo uning **Asosiy sinfi (Base class) konstruktori** ishga tushadi. Undan keyingina **Hosila sinf (Derived class) konstruktori** ishlaydi.

  * **Sababi:** Hosila sinf o'zining ishlashi davomida Asosiy sinfdan meros qilib olingan o'zgaruvchilardan foydalanishi mumkin. Shuning uchun, avval o'sha meros olinayotgan qism to'liq tayyor bo'lishi, xotiradan joy olib, boshlang'ich qiymatlarga ega bo'lishi shart.



### 4.2. Destruktorlarning ishlash tartibi (Pastdan yuqoriga)

Ob'yektning yashash tsikli tugab, xotiradan o'chirilayotganda jarayon teskarisiga aylanadi. Avval **Hosila sinf destruktori** , eng oxirida esa **Asosiy sinf destruktori** ishlaydi.

  * **Sababi:** Hosila sinf o'ziga tegishli bo'lgan resurslarni (masalan, dinamik xotira, ochiq fayllar) o'zi tozalashi kerak. Agar avval Asosiy sinf o'chirilib ketsa, Hosila sinf havoda osilib qoladi va uning ichidagi meros olingan ma'lumotlarga murojaat qilib bo'lmay qoladi.



### 4.3. Amaliy kod misoli

Bu jarayonni quyidagi oddiy kod orqali yaqqol ko'rish mumkin:
    
    
    #include <iostream>
    using namespace std;
    
    // Asosiy sinf
    class Asosiy {
    public:
        Asosiy() {
            cout << "1. Asosiy sinf konstruktori ishladi." << endl;
        }
        
        ~Asosiy() {
            cout << "4. Asosiy sinf destruktori ishladi." << endl;
        }
    };
    
    // Hosila sinf
    class Hosila : public Asosiy {
    public:
        Hosila() {
            cout << "2. Hosila sinf konstruktori ishladi." << endl;
        }
        
        ~Hosila() {
            cout << "3. Hosila sinf destruktori ishladi." << endl;
        }
    };
    
    int main() {
        cout << "--- Obyekt yaratilmoqda ---" << endl;
        Hosila obyekt; // Shu yerda konstruktorlar zanjiri ishga tushadi
        
        cout << "--- Dastur tugamoqda ---" << endl;
        // main funksiyasi tugashi bilan obyekt o'chiriladi va destruktorlar ishlaydi
        return 0;
    }

Dastur natijasi quyidagicha bo'ladi:
    
    
    --- Obyekt yaratilmoqda ---
    1. Asosiy sinf konstruktori ishladi.
    2. Hosila sinf konstruktori ishladi.
    --- Dastur tugamoqda ---
    3. Hosila sinf destruktori ishladi.
    4. Asosiy sinf destruktori ishladi.

### 4.4. Muhim qoida: parametrli konstruktorlar

Agar Asosiy sinf parametrli konstruktorga ega bo'lsa (ya'ni qiymat qabul qilsa), Hosila sinf yaratilayotganda bu qiymatni qanday berish kerak? Bunda **Member Initializer List** (A'zolarni initsializatsiya qilish ro'yxati) dan foydalaniladi:
    
    
    class Asosiy {
    public:
        Asosiy(int x) { cout << "Asosiy qiymat: " << x << endl; }
    };
    
    class Hosila : public Asosiy {
    public:
        // Hosila sinf konstruktori Asosiy sinf konstruktorini maxsus chaqirmoqda
        Hosila(int x, int y) : Asosiy(x) { 
            cout << "Hosila qiymat: " << y << endl; 
        }
    };

* * *

## Metodlarni qayta aniqlash (Method Overriding)

Tasavvur qiling, Asosiy sinfda biror harakatni amalga oshiradigan metod bor. Hosila sinf ham shu harakatni bajarishi kerak, lekin **o 'ziga xos usulda**. Ana shunday holatda Hosila sinf Asosiy sinfdagi metodni xuddi o'sha nom, xuddi o'sha parametrlar va xuddi o'sha qaytarish turi bilan qaytadan yozadi. Bu jarayon **Method Overriding (Metodlarni qayta aniqlash)** deb ataladi.

**Nima uchun kerak?**

Kodni umumlashtirish (Asosiy sinfda qolip yaratish) va shu bilan birga har bir ob'yektga individual xususiyat berish (Hosila sinfda aniq ishlash mantiqini yozish) uchun.

### 5.1. Asosiy sinfdagi asl metodga qanday murojaat qilinadi?

Hosila sinfda metodni qayta yozganimizdan so'ng, Asosiy sinfdagi asl metod "yashirinib" qoladi. Hosila sinf ob'yekti orqali chaqirilganda, faqat yangi yozilgan metod ishlaydi.

Lekin ba'zida bizga baribir Asosiy sinfdagi eski metod ham kerak bo'lib qoladi. Uni chaqirish uchun **Scope Resolution Operator (**`**::**`**)**(Qamrovni aniqlash operatori) dan foydalaniladi.

Sintaksis: 
    
    
    AsosiySinfNomi::metodNomi();

### 5.2. Amaliy kod misoli

Talabalarga tushuntirishda ko'pincha "Overloading" (metodlarni yuklash) va "Overriding" (qayta aniqlash) tushunchalari chalkashib ketadi. Quyidagi misol ayni Overriding jarayonini va asl metodni chaqirishni yaqqol ko'rsatadi:
    
    
    #include <iostream>
    using namespace std;
    
    // Asosiy sinf
    class Hayvon {
    public:
        void ovozChiqarish() {
            cout << "Hayvon qandaydir umumiy ovoz chiqarmoqda..." << endl;
        }
    };
    
    // Hosila sinf
    class Kuchuk : public Hayvon {
    public:
        // 1. Asosiy sinfdagi metodni override qilish (qayta aniqlash)
        void ovozChiqarish() {
            cout << "Kuchuk vovullamoqda: Vov-vov!" << endl;
        }
    
        // 2. Ichki metod orqali asl metodni chaqirish
        void eskiOvozniChaqirish() {
            cout << "Asl metodni chaqiramiz: ";
            Hayvon::ovozChiqarish(); // '::' operatori orqali murojaat
        }
    };
    
    int main() {
        Kuchuk oqtoy;
        
        // Bu Hosila sinfdagi yangi metodni ishga tushiradi
        oqtoy.ovozChiqarish(); 
        
        cout << "----------------------" << endl;
        
        // Bu yordamchi metod orqali eski metodni ishga tushiradi
        oqtoy.eskiOvozniChaqirish();
        
        cout << "----------------------" << endl;
        
        // Yoki main() funksiyasi ichidan to'g'ridan-to'g'ri eski metodni chaqirish:
        cout << "Main ichidan to'g'ridan-to'g'ri: ";
        oqtoy.Hayvon::ovozChiqarish(); 
    
        return 0;
    }

**Dastur natijasi:**
    
    
    Kuchuk vovullamoqda: Vov-vov!
    ----------------------
    Asl metodni chaqiramiz: Hayvon qandaydir umumiy ovoz chiqarmoqda...
    ----------------------
    Main ichidan to'g'ridan-to'g'ri: Hayvon qandaydir umumiy ovoz chiqarmoqda...

## 5.3. Muhim farq: Overloading va Overriding

  * **Overloading:** Bitta sinfning ichida bir xil nomli, lekin _parametrlari har xil_ bo'lgan metodlar yaratish.



  * **Overriding:** Asosiy va Hosila sinflar o'rtasida bir xil nomli va _parametrlari ham bir xil_ bo'lgan metodni qayta yozish.


