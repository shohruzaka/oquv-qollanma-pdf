![](https://www.notion.so/icons/fireworks_green.svg)

# Polimorfizm va Virtual funksiyalar.

**Polimorfizm** termini yunoncha "poly" (ko‘p) va "morph" (shakl) so‘zlaridan tashkil topgan bo‘lib, "ko‘p shakllilik" ma’nosini anglatadi. Kompyuter fanlari va dasturlash metodologiyasida **polimorfizm** -bu turli tipli obyektlarga yagona interfeys orqali murojaat qilish imkoniyatidir.

Ilmiy nuqtai nazardan polimorfizm dasturiy ta’minotni yanada yuqori darajada **abstrakt**(ya’ni batafsil narsalarni yashiradigan) qiladi. Boshqacha aytganda, dasturning asosiy qismi “bu nima qilishi kerak”ni biladi, lekin “buni qanday amalga oshirish kerak” degan batafsil ichki mexanizmni bilishga majbur emas.

### Eng muhim qismi - **ajratish (decoupling)** :

Polimorfizm tizimning qolgan qismini **obyektning aniq (konkret) realizatsiyasidan ajratib qo‘yadi**.

Ya’ni:

  * Dasturning bir qismi faqat **umumiy shartnoma** (interfeys) bilan ishlaydi.



  * Har xil obyektlar o‘zining ichki “qanday qilish” usulini o‘zi hal qiladi.



  * Natijada, siz biror joyni o‘zgartirsangiz, butun dastur buzilmaydi.



### Oddiy hayotiy misol:

Avtomobil haydashni tasavvur qiling. Siz faqat “gaz pedalini bosish”ni bilasiz (bu - yagona interfeys).  
Pedal ostida benzinli, elektr yoki gibrid dvigatel bo‘lsa ham, sizga farqi yo‘q - pedal bir xil ishlaydi.  
Bu yerda **polimorfizm** dvigatelning ichki tuzilishini sizdan ajratib qo‘yadi. Shuning uchun mashinani yangi modelga almashtirsangiz ham, haydash usulingiz o‘zgarmaydi.

**Xulosa:**  
Polimorfizm kodni “qattiq bog‘lanish”dan qutqarib, uni **moslashuvchan va kengaytiriladigan** qiladi. Bu zamonaviy dasturlashning eng kuchli vositalaridan biri - chunki katta loyihalarda kodni doimiy ravishda o‘zgartirish va kengaytirish kerak bo‘ladi.

* * *

### 1.2. Polimorfizmning dasturlashdagi o‘rni va ahamiyati

Polimorfizm bo‘lmagan taqdirda, dasturchi har bir yangi ma’lumot turi uchun alohida funksiyalar yoki mantiqiy shartlar (`if-else` yoki `switch-case`) yozishiga to‘g‘ri kelardi(_quyida batafsil kod bilan tushuntirilgan_). Polimorfizm quyidagi strategik afzalliklarni taqdim etadi:

  * **Kodning qayta ishlatilishi (Reusability):** Umumiy interfeys yoziladi va u ko‘plab turli klasslar uchun xizmat qiladi.



  * **Ochiqlik/Yopiqlik tamoyili (Open/Closed Principle):** Tizim yangi funksionallik qo‘shish uchun ochiq, lekin mavjud kodni o‘zgartirish uchun yopiq bo‘ladi.



  * **Murakkablikni boshqarish:** Dasturchi "qanday bajarish" (implementation) haqida emas, balki "nima qilish" (interface) haqida qayg‘uradi.



**Open/Closed Principle (Ochiqlik/Yopiqlik tamoyili) — batafsil va sodda tushuntirish**

Bu tamoyil dasturlashdagi **SOLID** tamoyillarining ikkinchisi (O harfi) bo‘lib, Robert C. Martin (Uncle Bob) tomonidan 2000-yillarda taklif qilingan. U zamonaviy dasturlashning eng muhim qoidalaridan biri hisoblanadi.

### Oddiy til bilan aniq ta’rifi:

> **Dasturiy ta’minotning har qanday komponenti (class, modul, funksiya va h.k.) yangi funksiyalarni qo‘shish uchun ochiq bo‘lishi kerak, lekin mavjud kodni o‘zgartirish uchun yopiq bo‘lishi kerak.**

Ya’ni:

  * **Ochiq (Open)** = Yangi xususiyat yoki yangi turdagi ob’yekt qo‘shish oson bo‘lsin.



  * **Yopiq (Closed)** = Allaqaqon yozilgan va sinovdan o‘tgan kodni hech qachon o‘zgartirmaslik kerak.



Open/Closed Principle — “Yangi narsalarni qo‘shish uchun faqat yangi kod yoz, eski kodga qo‘l tegizma” degan qoida. Polimorfizm (virtual funksiyalar, interfeyslar) esa bu qoidani C++ da eng oson va toza amalga oshirish usulidir.

* * *

### 1.3. Polimorfizmning tasnifi (Taxonomiyasi)

C++ va zamonaviy dasturlash tillarida polimorfizm asosan ikki yirik guruhga bo‘linadi:

#### Statik Polimorfizm (Compile-time Polymorphism)

Statik polimorfizmda qaysi funksiya yoki metod chaqirilishi **kompilyatsiya jarayonida** aniqlanadi. Bu "Erta bog‘lanish" (**Early Binding**) deb ham ataladi.

  * **Funksiyalarni qayta yuklash (Function Overloading):** Bir xil nomli, ammo parametrlari soni yoki turi bilan farq qiluvchi funksiyalar.



  * **Operatorlarni qayta yuklash (Operator Overloading):** Standart operatorlarning (`+`, , , `<<`) maxsus klasslar uchun yangi ma’no kasb etishi.



  * **Parametrik Polimorfizm (Templates):** Tipdan mustaqil algoritmlar yaratish.



#### Dinamik Polimorfizm (Run-time Polymorphism)

Dinamik polimorfizmda qaysi funksiya bajarilishi dastur **ishlab turgan vaqtda (runtime)** obyektning haqiqiy turiga qarab aniqlanadi. Bu "Kech bog‘lanish" (**Late Binding**) deb ataladi va asosan **Virtual funksiyalar** yordamida amalga oshiriladi.

* * *

### 1.4. Statik va Dinamik polimorfizmning qiyosiy tahlili

Quyidagi jadvalda ushbu ikki yondashuvning texnik farqlari keltirilgan:

**Xususiyat**| **Statik Polimorfizm**| **Dinamik Polimorfizm**  
---|---|---  
  
**Bog 'lanish vaqti**| Kompilyatsiya vaqtida| Dastur ijrosi (Runtime) vaqtida  
  
**Mexanizm**|  Overloading, Templates| Virtual functions, Inheritance  
  
**Tezkorlik**|  Yuqori (chunki manzil oldindan ma'lum)| Bir oz pastroq (VTable orqali qidirish)  
  
**Moslashuvchanlik**|  Chegaralangan| Juda yuqori  
  
**Xotira sarfi**|  Kamroq| Ko'proq (VTable va VPTR hisobiga)  
  
* * *

**1.5. "Yagona interfeys — ko'p shakllilik" tamoyili**  
Polimorfizmning mohiyatini matematik tarzda quyidagicha ifodalash mumkin:  
Faraz qilaylik, bizda _**A**_ asosiy klassi va undan meros olgan _**B**_ hamda _**C**_ klasslari mavjud. Agar _f_ funksiyasi _**A**_ turidagi ko‘rsatkichni qabul qilsa: 

f(A∗ptr)f(A* ptr)f(A∗ptr)﻿

Dastur ijrosi vaqtida `ptr` obyekti _**B**_ ga ham, _**C**_ ga ham ishora qilishi mumkin va _**f**_ funksiyasi o‘zini har bir holatda turlicha tutadi: 

f(ptr)−>Executef(ptr) -> Executef(ptr)−>Execute﻿ B::method() B::method()B::method()﻿ or C::method()C::method()C::method()﻿

Ushbu mexanizm dasturiy ta’minot iyerarxiyasini barpo etishda poydevor vazifasini o‘taydi. Keyingi boblarda biz ushbu nazariyani amaliyotga ko‘chirish uchun C++ tilining maxsus instrumentlari — virtual funksiyalar va ko‘rsatkichlar bilan ishlashni batafsil ko‘rib chiqamiz.

* * *

## Statik Polimorfizm (Kompilyatsiya vaqtidagi bog‘lanish)

Statik polimorfizm — bu dastur hali ishga tushmasidan oldin, ya’ni kodimiz kompilyatsiya qilinayotgan vaqtda qaysi funksiya ishlashini aniqlab olishdir. Buni "Erta bog‘lanish" (**Early Binding**) deb ham atashadi.

### 2.1. Funksiyalarni qayta yuklash (Function Overloading)

Bu statik polimorfizmning eng keng tarqalgan turi. Bir xil nomli, lekin turli vazifalarni bajaruvchi funksiyalarni yaratishni anglatadi.

**Hayotiy misol:** "Chizmoq" buyrug‘ini olaylik. Agar sizga "Aylana chiz" desam, siz aylanaga xos parametrlarni (radius) ishlatasiz. Agar "To‘rtburchak chiz" desam, boshqa parametrlarni (bo‘yi va eni) ishlatasiz. Buyruq bitta ("Chiz"), lekin bajarilish usuli har xil.
    
    
    #include <iostream>
    using namespace std;
    
    class Hisoblagich {
    public:
        // Ikkita butun sonni qo'shish
        int qoshish(int a, int b) {
            return a + b;
        }
    
        // Uchta butun sonni qo'shish
        int qoshish(int a, int b, int c) {
            return a + b + c;
        }
    
        // Ikkita haqiqiy (double) sonni qo'shish
        double qoshish(double a, double b) {
            return a + b;
        }
    };

Bu yerda kompilyator qaysi `qoshish` funksiyasini ishlatishni siz bergan argumentlar soni va turiga qarab **oldindan** bilib oladi.

* * *

### 2.2. Operatorlarni qayta yuklash (Operator Overloading)

C++ tilida biz standart operatorlarni (`+`, `-`, `*`, `<<`) o‘zimiz yaratgan klasslar uchun ham ishlatishimiz mumkin. Bu kodni o‘qishni ancha osonlashtiradi.

**Misol:** Ikkita kompleks sonni qo‘shish kerak bo‘lsin. `son1.add(son2)` deb yozgandan ko‘ra, oddiygina `son1 + son2` deb yozish tabiiyroq ko‘rinadi.

* * *

### 2.3. Shablonlar (Templates)

Andozalar bizga shunday funksiya yoki klass yaratishga imkon beradiki, u har qanday ma’lumot turi (`int`, `float`, `double`) bilan birdek ishlayveradi. Bu ham statik polimorfizmga kiradi, chunki kompilyator har bir ma’lumot turi uchun funksiyaning alohida nusxasini o‘zi avtomatik yaratib chiqadi.
    
    
    template <typename T>
    T maksimal(T a, T b) {
        return (a > b) ? a : b;
    }
    
    // Ishlatilishi:
    maksimal(10, 20);       // int uchun ishlaydi
    maksimal(5.5, 2.1);     // double uchun ishlaydi

* * *

### 2.4. Nima uchun "Erta bog‘lanish"?

Statik polimorfizmda barcha qarorlar **kompilyator** tomonidan qabul qilinadi. Dastur ishga tushganida ("Runtime"), qaysi kod segmenti bajarilishi allaqachon aniq bo‘ladi. Bu dasturning juda tez ishlashini ta’minlaydi, chunki qo‘shimcha qidirish jarayonlariga vaqt sarflanmaydi.

**Xulosa:**

  * **Afzalligi:** Tezkorlik (speed).



  * **Kamchiligi:** Dastur ishga tushgandan keyin o‘zgaruvchan (dinamik) qarorlar qabul qila olmaydi.



* * *

## Dinamik Polimorfizm va Vorislik (Inheritance)

Dinamik polimorfizm — bu dastur **ishlab turgan vaqtda (Runtime)** qaysi funksiya chaqirilishini aniqlashdir. Bu asosan klasslar o'rtasidagi vorislik munosabatlariga tayanadi.

#### 3.1. Ko'rsatkichlar va Vorislikning o'zaro bog'liqligi

C++ tilining juda muhim qoidasi bor: **Asosiy klass (Base class) turidagi ko 'rsatkich orqali uning istalgan hosilaviy klass (Derived class) obyektiga murojaat qilish mumkin.**

**Sodda misol:**  
Universitetda har bir **Student** (Talaba) aslida bir **User** (Foydalanuvchi) hisoblanadi. Shuning uchun tizimda talabani "Foydalanuvchi" sifatida ro'yxatga olishimiz mumkin.
    
    
    User* u = new Student(); // Bu mutlaqo to'g'ri kod!

#### 3.2. Muammo: Nega bizga polimorfizm kerak?

Tasavvur qiling, bizda barcha foydalanuvchilarning ma'lumotlarini ekranga chiqaradigan funksiya bor. Har bir foydalanuvchi turiga qarab (Talaba bo'lsa - baholari, O'qituvchi bo'lsa - fani) turlicha ma'lumot chiqishi kerak.

**Keling, virtual funksiyalarsiz kodni ko 'ramiz:**
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    // Ota klass
    class User {
    public:
        void info() {
            cout << "Bu tizim foydalanuvchisi." << endl;
        }
    };
    
    // Farzand klass
    class Student : public User {
    public:
        void info() {
            cout << "Bu talaba. Uning o'rtacha bali: 4.5" << endl;
        }
    };
    
    int main() {
        User* userPtr;      // Ota klass ko'rsatkichi
        Student s;          // Talaba obyekti
    
        userPtr = &s;       // Ko'rsatkichni talabaga yo'naltirdik
    
        // DIQQAT: Mana shu joyda muammo chiqadi!
        userPtr->info(); 
    
        return 0;
    }

**Natija:**`Bu tizim foydalanuvchisi` chiqadi.

**Kutilgan natija:**`Bu talaba. Uning o'rtacha bali: 4.5` chiqishi kerak edi.

#### 3.3. Nima uchun bunday bo'ldi? (Erta bog'lanish)

Kompilyator kodni o'qiyotganda shunday o'ylaydi:

> "Menga `userPtr` degan ko'rsatkich berildi. Uning turi `User` klassiga tegishli. Demak, men `User` klassidagi `info()` funksiyasini chaqiraman."

Kompilyator ko'rsatkichning ichida **haqiqatda kim turganiga** (Talabami yoki O'qituvchimi) qaramaydi. U faqat ko'rsatkichning **turiga** qaraydi. Buni dasturlashda **Erta bog 'lanish (Early Binding)** deyiladi.

### 3.4. Bu muammo qachon halal beradi?

Agar sizda 1000 ta foydalanuvchi bo'lsa va ularning ichida talabalar, o'qituvchilar, adminlar aralash bo'lsa, siz bitta sikl (`loop`) ichida hamma uchun `info()` funksiyasini chaqirmoqchi bo'lsangiz, hammasi uchun bir xil "Bu tizim foydalanuvchisi" degan yozuv chiqaveradi. Bu esa xato.

Bizga shunday mexanizm kerakki, u ko'rsatkichning turiga emas, **ko 'rsatkich ishora qilib turgan obyektning asl turiga** qarab ish tutsin.

* * *

## Virtual funksiyalar — Polimorfizmning asosi

Oldingi bobda ko'rdikki, ota klass ko'rsatkichi har doim o'zining funksiyasini chaqirishga harakat qilar ekan. Dasturimiz ko'rsatkich ishora qilib turgan **haqiqiy obyektni** (Talabami yoki O'qituvchimi) tanishi uchun bizga **Virtual funksiyalar** kerak.

#### 4.1. `virtual` kalit so'zi

`virtual` so'zi — bu kompilyatorga berilgan maxsus buyruqdir. U: _" Hoy kompilyator, bu funksiyaga hozir tegma, uning qaysi birini ishlatishni dastur ishga tushganda, obyektning turiga qarab aniqlaymiz"_, degan ma'noni anglatadi.

#### 4.2. Muammoning yechimi (Amaliy kod)

Keling, `User` va `Student` misolimizni `virtual` yordamida qayta yozamiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class User {
    public:
        // Funksiya oldiga 'virtual' so'zini qo'shamiz
        virtual void info() {
            cout << "Bu umumiy tizim foydalanuvchisi." << endl;
        }
    };
    
    class Student : public User {
    public:
        // Ota klassdagi funksiyani qayta yozamiz (Override)
        void info() override { 
            cout << "Bu talaba. Uning o'rtacha bali: 4.5" << endl;
        }
    };
    
    class Teacher : public User {
    public:
        void info() override {
            cout << "Bu o'qituvchi. Uning fani: Ma'lumotlar tuzilmasi." << endl;
        }
    };
    
    int main() {
        User* u1 = new Student();
        User* u2 = new Teacher();
    
        u1->info(); // Natija: Bu talaba. Uning o'rtacha bali: 4.5
        u2->info(); // Natija: Bu o'qituvchi. Uning fani: Ma'lumotlar tuzilmasi.
    
        return 0;
    }

#### 4.3. Bu qanday ishladi? (Kech bog'lanish / Late Binding)

Endi `u1->info()` chaqirilganda, kompilyator shunchaki `User` klassiga yugurib bormaydi. U obyektning ichiga qaraydi va u yerda **Student** turganini ko'radi. `virtual` so'zi borligi sababli, u aynan `Student` klassidagi `info()` funksiyasini ishga tushiradi.

Buni **Kech bog 'lanish (Late Binding)** deyiladi, chunki qaror kompilyatsiya vaqtida emas, dastur ishlab turgan vaqtda qabul qilindi.

#### 4.4. `override` spetsifikatori (C++11)

Kodda e'tibor bergan bo'lsangiz, `Student` va `Teacher` klasslarida `override` so'zini ishlatdik. Bu majburiy emas, lekin juda foydali:

  * U kompilyatorga: "Men hozir ota klassdagi funksiyani atayin qayta yozyapman", deb aytadi.



  * Agar siz ota klassdagi funksiya nomini xato yozib qo'ysangiz (masalan, `Info()` o'rniga `infoo()`), kompilyator darrov xato beradi. Bu xavfsizlik uchun kerak.



#### 4.5. Nima uchun bu juda muhim?

Tasavvur qiling, sizda universitetdagi barcha foydalanuvchilar ro'yxati (massiv) bor:
    
    
    User* users[2];
    users[0] = new Student();
    users[1] = new Teacher();
    
    for(int i = 0; i < 2; i++) {
        users[i]->info(); // Har biri o'ziga xos ma'lumotni chiqaradi!
    }

Siz massiv ichida kim borligini bilishingiz shart emas. Har bir obyekt "o'zini tanitishni" o'zi biladi. Mana shu haqiqiy **Polimorfizm**!

* * *

## Ichki mexanizm: VTable va VPTR

Dastur ishga tushganida (Runtime) qaysi funksiya chaqirilishini aniqlash uchun C++ maxsus ma'lumotlar tuzilmasidan foydalanadi.

### 5.1. VTable (Virtual Table) nima?

**VTable** — bu kompilyator tomonidan virtual funksiyalari bor har bir klass uchun yaratiladigan **statik massiv (jadval)**.

  * Agar klassda kamida bitta `virtual` funksiya bo'lsa, kompilyator shu klass uchun bitta VTable yaratadi.



  * Bu jadvalda shu klassga tegishli virtual funksiyalarning **xotiradagi manzillari (address)** saqlanadi.



**Misol:** Bizning `User`, `Student` va `Teacher` klasslarimiz uchun alohida jadvallar tuziladi:

  1. **User VTable:** `User::info()` manzili.



  2. **Student VTable:** `Student::info()` manzili.



  3. **Teacher VTable:** `Teacher::info()` manzili.



### 5.2. VPTR (Virtual Pointer) nima?

**VPTR** — bu virtual funksiyalari bor klassdan olingan har bir **obyekt** ichiga kompilyator tomonidan yashirincha qo'shib qo'yiladigan **ko 'rsatkich (pointer)**.

  * Har safar yangi obyekt olinganda (`new Student()`), u bilan birga yashirin `vptr` ham yaratiladi.



  * Bu `vptr` aynan shu klassga tegishli bo'lgan **VTable** 'ga ishora qilib turadi.



### 5.3. Funksiya chaqirilish jarayoni (Zanjir)

Qachonki biz `u1->info()` deb yozsak, protsessor quyidagi ketma-ketlikni bajaradi:

  1. **Obyektga boradi:** `u1` ishora qilayotgan xotira blokini topadi.



  2. **VPTR 'ni topadi:** Obyekt ichidagi yashirin ko'rsatkichni o'qiydi.



  3. **VTable 'ga o'tadi:** `vptr` orqali tegishli jadvalga (masalan, Student VTable) boradi.



  4. **Manzilni oladi:** Jadval ichidan `info()` funksiyasining xotiradagi aniq manzilini oladi.



  5. **Bajaradi:** O'sha manzilga sakrab, kodni ishga tushiradi.



### 5.4. Xotira va Tezlikka ta'siri

Virtual funksiyalardan foydalanishning "to'lovi" bor:

  * **Xotira sarfi:** Har bir obyekt ichida bitta ko'rsatkich (odatda 8 bayt) uchun qo'shimcha joy ketadi.



  * **Tezlik:** Oddiy funksiyaga qaraganda virtual funksiya bir oz (mikro-soniyalarda) sekinroq ishlaydi, chunki u jadval orqali "qidirish" (lookup) bosqichidan o'tadi.



> **Qiziqarli fakt:** Agar klassingizda hech qanday o'zgaruvchi bo'lmasa-yu, lekin bitta virtual funksiyasi bo'lsa, `sizeof(Klass)` kamida 8 baytni (ko'rsatkich hajmini) ko'rsatadi.

* * *

## Virtual Destruktorlar 

Obyekt bilan ishni tugatganimizdan so'ng, u egallab turgan xotirani bo'shatishimiz kerak. Buning uchun `delete` operatori va **destruktor** ishlatiladi.

#### 6.1. Muammo: Xotira "sizib chiqishi" (Memory Leak)

Agar biz ota klass (`User`) ko'rsatkichi orqali farzand klass (`Student`) obyektini o'chirmoqchi bo'lsak va ota klassning destruktori `virtual` bo'lmasa, kutilmagan holat yuz beradi.

**Keling, xatoli kodni ko 'ramiz:**
    
    
    #include <iostream>
    using namespace std;
    
    class User {
    public:
        User() { cout << "User yaratildi\n"; }
        ~User() { cout << "User o'chirildi (Destruktor)\n"; } // Oddiy destruktor
    };
    
    class Student : public User {
        int* baholar;
    public:
        Student() { 
            baholar = new int[100]; // Dinamik xotira ajratish
            cout << "Student yaratildi va xotira ajratildi\n"; 
        }
        ~Student() { 
            delete[] baholar; // Xotirani bo'shatish
            cout << "Student o'chirildi va xotira tozalandi\n"; 
        }
    };
    
    int main() {
        User* u = new Student();
        delete u; // DIQQAT: Bu yerda nima sodir bo'ladi?
        return 0;
    }

**Natija:**

  1. User yaratildi



  2. Student yaratildi...



  3. **User o 'chirildi (Destruktor)**



**Muammo nimada?** `Student` klassining destruktori ishlamay qoldi! Natijada `baholar` uchun ajratilgan xotira bo'shatilmadi. Bu dastur xotirasining to'lib qolishiga (memory leak) olib keladi.

#### 6.2. Yechim: `virtual` destruktor

Kompilyatorga "avval farzandning destruktorini, keyin otanikini ishlat" deb aytishimiz uchun ota klassning destruktori oldiga `virtual` so'zini qo'shishimiz shart.

**To 'g'rilangan kod:**
    
    
    class User {
    public:
        virtual ~User() { // Virtual destruktor
            cout << "User o'chirildi\n"; 
        }
    };

Endi `delete u;` buyrug'i berilganda, C++ **VTable** orqali qaradi va obyekt aslida `Student` ekanini ko'rib, birinchi bo'lib `~Student()` ni, keyin esa `~User()` ni chaqiradi. Xotira to'liq tozalanadi!

#### 6.3. Oltin qoida

Agar klassingizda kamida bitta `virtual` funksiya bo'lsa yoki bu klassdan kimdir meros olishi ehtimoli bo'lsa — **har doim destruktorni virtual qiling.**

### 6.4. Nima uchun hamma destruktorlar `virtual` emas?

C++ da hech narsa "tekin" emas. Agar destruktorni `virtual` qilsangiz, klassga **VPTR** va **VTable** qo'shiladi (5-bobda ko'rganimizdek). Agar siz meros olishni rejalashtirmagan bo'lsangiz, ortiqcha xotira sarflamaslik uchun destruktor oddiy qoldiriladi.

* * *

## Eng oddiy va amaliy misol: Shakllar (Shape)
    
    
    #include <iostream>
    #include <vector>
    #include <memory>   // smart pointer uchun
    
    // ====================== YAGONA INTERFEYS ======================
    class Shakl {
    public:
        virtual ~Shakl() = default;                    // virtual destructor — muhim!
        virtual void chiz() const = 0;                 // sof virtual funksiya (pure virtual)
        virtual double yuzaHisobla() const = 0;        // yana bir sof virtual funksiya
    };
    
    // ====================== KONKRET SINFLAR ======================
    class Doira : public Shakl {
        double radius;
    public:
        Doira(double r) : radius(r) {}
        void chiz() const override {
            std::cout << "🟢 Doira chizildi (radius = " << radius << ")\n";
        }
        double yuzaHisobla() const override {
            return 3.14159 * radius * radius;
        }
    };
    
    class Kvadrat : public Shakl {
        double tomon;
    public:
        Kvadrat(double t) : tomon(t) {}
        void chiz() const override {
            std::cout << "🔲 Kvadrat chizildi (tomon = " << tomon << ")\n";
        }
        double yuzaHisobla() const override {
            return tomon * tomon;
        }
    };
    
    class Uchburchak : public Shakl {
        double a, b, c;
    public:
        Uchburchak(double aa, double bb, double cc) : a(aa), b(bb), c(cc) {}
        void chiz() const override {
            std::cout << "🔺 Uchburchak chizildi\n";
        }
        double yuzaHisobla() const override {
            double p = (a + b + c) / 2.0;               // Heron's formula
            return sqrt(p * (p - a) * (p - b) * (p - c));
        }
    };
    
    // ====================== CLIENT KODI (decoupling namoyishi) ======================
    void barchaShakllarniChiz(const std::vector<std::unique_ptr<Shakl>>& shakllar) {
        for (const auto& shakl : shakllar) {
            shakl->chiz();                    // yagona interfeys orqali chaqirilmoqda!
            std::cout << "Yuzasi: " << shakl->yuzaHisobla() << "\n\n";
        }
    }
    
    int main() {
        std::vector<std::unique_ptr<Shakl>> shakllar;
    
        shakllar.push_back(std::make_unique<Doira>(5.0));
        shakllar.push_back(std::make_unique<Kvadrat>(4.0));
        shakllar.push_back(std::make_unique<Uchburchak>(3, 4, 5));
    
        std::cout << "=== Barcha shakllar chizilmoqda ===\n";
        barchaShakllarniChiz(shakllar);
    
        return 0;
    }
