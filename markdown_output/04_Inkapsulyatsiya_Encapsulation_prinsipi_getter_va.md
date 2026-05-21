![](https://www.notion.so/icons/flag-pennant_green.svg)

# Inkapsulyatsiya (Encapsulation) prinsipi. getter va setter funksiyalari. this ko‘rsatkichi.

* * *

## Inkapsulyatsiya (Encapsulation)

### 1.1 Encapsulation tamoyili nima va nima uchun `private` tavsiya etiladi?

Dasturlashda **Encapsulation** — bu ma'lumotlarni va u ma'lumotlar bilan ishlovchi funksiyalarni bitta "qobiqqa" (klassga) o'rash hamda ularni tashqi aralashuvdan himoya qilishdir.

### Nima uchun `private` qilish kerak? (Hayotiy misol)

Tasavvur qiling, sizda **" Hamyon"** degan klass bor. Unda `int pul_miqdori` degan o'zgaruvchi bor.

  * Agar u `**public**` bo'lsa, istalgan odam (dasturning istalgan qismi) hamyoningizni ochib, ichidagi pulni o'zgartirishi mumkin: `hamyon.pul_miqdori = 0;` (Hatto minus qilib qo'yishi ham mumkin).



  * Agar u `**private**` bo'lsa, unga hech kim to'g'ridan-to'g'ri tega olmaydi. Pul qo'shish yoki olish uchun faqat siz ruxsat bergan "tugmalar" (metodlar) orqali ishlashga majbur bo'ladi.



### `private` saqlashning 3 ta asosiy sababi:

  1. **Nazorat (Control):** Foydalanuvchi ma'lumotni noto'g'ri o'zgartirib qo'ymasligi uchun. Masalan, "Yosh" o'zgaruvchisiga -100 deb qiymat berishning oldini olasiz.



  2. **Xavfsizlik (Security):** Klassning ichki ishlash mexanizmini yashirasiz. Tashqaridagi foydalanuvchi klass qanday ishlashini bilishi shart emas, u shunchaki tayyor funksiyadan foydalansa bo'ldi.



  3. **O 'zgartirish osonligi (Flexibility):** Agar kelajakda klass ichidagi o'zgaruvchi nomini o'zgartirsangiz (masalan, `ism`ni `full_name`ga), `private` bo'lgani uchun faqat klass ichini to'g'rilaysiz. Agar u `public` bo'lganida, butun dastur bo'ylab o'sha o'zgaruvchi ishlatilgan yuzlab joylarni tahrirlashingiz kerak bo'lardi.



**Kodda ko 'rinishi:**
    
    
    class BankHisobi {
    private:
        double balans; // Tashqaridan ko'rinmaydi
    
    public:
        // Faqat shu funksiya orqali balansni ko'rish mumkin
        double getBalans() {
            return balans;
        }
    };

## Getter va Setter funksiyalari qanday vazifani bajaradi?

Yuqorida biz o'zgaruvchilarni `private` (maxfiy) qilishni o'rgandik. Endi savol tug'iladi: **" Agar o'zgaruvchi maxfiy bo'lsa, undagi ma'lumotni qanday o'qiymiz yoki o'zgartiramiz?"**

Aynan shu yerda bizga **Getter** va **Setter** yordamga keladi. Bular maxfiy ma'lumotlar omboriga kirish uchun xizmat qiladigan "shisha darcha" va "maxsus eshik"ka o'xshaydi.

**Getter nima?**

**Getter** — bu `private` o'zgaruvchining qiymatini **faqat o 'qish** (olish) uchun xizmat qiladigan funksiya.

  * U har doim o'zgaruvchi bilan bir xil turdagi qiymat qaytaradi (`int`, `string` va h.k.).



  * Odatda nomi `get` so'zi bilan boshlanadi (masalan: `getName()`).



**Setter nima?**

**Setter** — bu `private` o'zgaruvchining qiymatini **o 'zgartirish** (yangi qiymat berish) uchun xizmat qiladigan funksiya.

  * U hech qanday qiymat qaytarmaydi (`void`).



  * U bitta parametr qabul qiladi (yangi beriladigan qiymat).



  * Odatda nomi `set` so'zi bilan boshlanadi (masalan: `setName()`).



### Kod misolida ko'ramiz

Keling, `Shaxs` degan klass yaratamiz:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Shaxs {
    private:
        string ism; // Maxfiy o'zgaruvchi
    
    public:
        // SETTER - qiymat o'rnatish uchun
        void setIsm(string n) {
            ism = n;
        }
    
        // GETTER - qiymatni olish uchun
        string getIsm() {
            return ism;
        }
    };
    
    int main() {
        Shaxs odam;
        
        // odam.ism = "Ali"; // XATO! Chunki ism private.
        
        odam.setIsm("Ali"); // Setter orqali qiymat berdik
        cout << "Ismi: " << odam.getIsm(); // Getter orqali ekranga chiqardik
        
        return 0;
    }

### Nima uchun bu kerak?

Siz: "Baribir o'zgaruvchini o'zgartiryapmiz-ku, nega to'g'ridan-to'g'ri `public` qilib qo'ya qolmadik?" deb so'rashingiz mumkin.

**Asosiy sabab:** Biz Setter funksiyasi ichida **nazorat** o'rnata olamiz. Masalan, ism bo'sh bo'lmasligini yoki juda uzun bo'lib ketmasligini tekshirishimiz mumkin. Oddiy `public` o'zgaruvchida bunday qilib bo'lmaydi.

💡

  * **Getter** — "Menga qiymatni ko'rsat".



  * **Setter** — "Qiymatni mana bunga o'zgartir".



## Ma'lumotlarni tekshirish (Validation) nima?

Setter funksiyasi ichida ma'lumotlarni tekshirish (validation) nima uchun muhim? Masalan, "Yosh" o'zgaruvchisiga -5 qiymati berilishining oldini qanday olish mumkin?

Agar o'zgaruvchi `public` bo'lsa, foydalanuvchi unga mantiqsiz qiymatlarni (masalan, yoshga -5, haroratga -1000) berib yuborishi mumkin. Bu esa dasturning xato ishlashiga yoki "qulashiga" olib keladi.

**Validation nima?**

Bu — Setter funksiyasi ichiga qo'yilgan kichik "bojxona" yoki "filtr"dir. Ma'lumot o'zgaruvchiga yetib bormasidan oldin, u bizning shartlarimizga mos kelish-kelmasligi tekshiriladi.

### Kod misolida tahlil qilamiz

Tasavvur qiling, bizda `User` (Foydalanuvchi) klassi bor va uning yoshi hech qachon manfiy bo'lishi mumkin emas:
    
    
    #include <iostream>
    using namespace std;
    
    class User {
    private:
        int yosh;
    
    public:
        // Setter funksiyasi - tekshirish bilan
        void setYosh(int y) {
            if (y >= 0 && y <= 150) { // Shart: Yosh 0 dan kichik va 150 dan katta bo'lmasligi kerak
                yosh = y;
                cout << "Yosh muvaffaqiyatli saqlandi." << endl;
            } else {
                // Agar shart bajarilmasa, qiymat o'zgartirilmaydi
                cout << "XATO: Noto'g'ri yosh kiritildi! (0-150 oraliqda bo'lsin)" << endl;
            }
        }
    
        int getYosh() {
            return yosh;
        }
    };
    
    int main() {
        User prof;
        
        prof.setYosh(-5);  // Ekranda XATO xabari chiqadi, yosh o'zgarmaydi
        prof.setYosh(35);  // Bu to'g'ri, yosh 35 ga teng bo'ladi
        
        return 0;
    }

### Nima uchun bu juda muhim?

  1. **Dastur barqarorligi:** Dasturingiz kutilmagan mantiqiy xatolardan himoyalanadi.



  2. **Ma 'lumotlar butunligi:** Bazangizga yoki xotiraga faqat toza va to'g'ri ma'lumotlar yoziladi.



  3. **Foydalanuvchiga yordam:** Noto'g'ri ma'lumot kiritilganda dastur jimgina xato ishlash o'rniga, foydalanuvchini ogohlantirishi mumkin.



💡

Setter — bu shunchaki qiymat beruvchi funksiya emas, u klassning qo'riqchisidir. U ruxsat bermasa, hech qanday noto'g'ri ma'lumot klass ichkarisiga kirmaydi.

* * *

# `this` ko'rsatkichi (pointer)

### 3.1 `this` nima va u aynan nimaga ishora qiladi?

C++ tilida `this` — bu har bir klass metodining (funksiyasining) ichida yashirincha mavjud bo'lgan maxsus ko'rsatkichdir. Uni tushunish uchun oddiygina "o'zim" degan so'zni eslang.

`**this**`**nima degani?**

`this` — bu **hozirgi vaqtda ishlayotgan obyektning xotiradagi manzili**.

Tasavvur qiling, sizda `Talaba` klassi bor va undan `ali` hamda `vali` degan ikkita obyekt yaratdingiz.

  * Agar `ali.tanishish()` funksiyasi ishlayotgan bo'lsa, u funksiya ichidagi `this` aynan **ali** ga ishora qiladi.



  * Agar `vali.tanishish()` ishlayotgan bo'lsa, `this` aynan **vali** ga ishora qiladi.



### Nima uchun u kerak?

Kompyuter bir vaqtning o'zida o'nlab obyektlar bilan ishlashi mumkin. Metod (funksiya) ichida kod yozayotganingizda, o'sha funksiya qaysi obyekt uchun chaqirilganini kompyuter aynan `this` orqali bilib oladi.

### Kodda qanday ko'rinadi?

Aslida, siz klass ichida biror o'zgaruvchini ishlatganingizda, C++ uni orqa fonda `this->` orqali chaqiradi, lekin biz buni ko'rmaymiz.
    
    
    class Mashina {
    public:
        string model;
    
        void chopEt() {
            // Biz odatda bunday yozamiz:
            cout << model << endl;
    
            // Lekin kompyuter buni aslida bunday tushunadi:
            cout << this->model << endl; 
        }
    };

### Hayotiy misol

Tasavvur qiling, o'qituvchi sinfga qarab: **" Ismingni ayt"** dedi.

  * Agar u Aliga qarab gapirayotgan bo'lsa, **Ali o 'z ismini** aytadi.



  * Agar Valiga qarab gapirayotgan bo'lsa, **Vali o 'z ismini** aytadi.



Bu yerda "ismingni" degan so'z — bu o'zgaruvchi, o'qituvchi kimga qarayotgani esa — bu `this`.

💡

`this` — bu obyektning o'z-o'ziga ishora qilishi. U har doim klassning **metodlari ichidagina** mavjud bo'ladi (statik metodlardan tashqari).

### 3.2 Ismlar to'qnashuvi (Naming Conflict) va yechimi

Agar sizda `ism` degan o'zgaruvchi bo'lsa va funksiya parametri ham `ism` deb nomlansa, kompyuter qaysi biri qaysi ekanini ajrata olmay qoladi. U eng "yaqin" o'zgaruvchini (ya'ni parametrni) oladi.

**Xato kod misoli:**
    
    
    class Talaba {
    public:
        string ism;
    
        void setIsm(string ism) {
            ism = ism; // BU XATO! Kompyuter parametrni parametrga o'zlashtiradi.
                       // Klassning o'zgaruvchisi o'zgarmay qolaveradi.
        }
    };

**Yechim:**`**this**`**orqali ajratish**

`this->` prefiksi kompyuterga: **" Bu o'zgaruvchi hozirgi klassga tegishli"** deb aniq ko'rsatma beradi. `this` ishlatilmagan o'zgaruvchi esa funksiya parametri deb qabul qilinadi.

**To 'g'ri kod misoli:**
    
    
    class Talaba {
    public:
        string ism;
    
        void setIsm(string ism) {
            // this->ism — bu klassning a'zosi
            // ism — bu funksiyaga kelgan parametr
            this->ism = ism; 
        }
    };

💡

`this->` — bu **" Mening ichimdagi ..."** degan ma'noni beradi.

  * `this->yosh = yosh;` — mening ichimdagi `yosh` o'zgaruvchisiga, tashqaridan kelgan `yosh` qiymatini ber.



### 3.3 Method Chaining — `this` yordamida metodlar zanjiri

Bu mavzu C++ tilida kodni juda chiroyli va qisqa yozish imkonini beradi. Odatda biz har bir funksiyani alohida qatorda chaqiramiz. **Method Chaining** esa ularni xuddi zanjirdek bir-biriga ulab yuboradi.

**Oddiy chaqirish & zanjirli chaqirish**

Tasavvur qiling, bizda `Robot` klassi bor. Uni sozlash uchun quyidagicha yozishimiz mumkin:

  * **Oddiy usul:**
        
        myRobot.setName("Titan");
        myRobot.setVersion(2.0);
        myRobot.setPower(100);




  * **Zanjirli usul (Method Chaining):**
        
        myRobot.setName("Titan").setVersion(2.0).setPower(100);




### Bu qanday ishlaydi?

Bunday zanjir hosil qilish uchun har bir `set` funksiyasi o'z ishini bajarib bo'lgach, **obyektning o 'zini (manzilini)** qaytarishi kerak. Shunda keyingi funksiya o'sha qaytib kelgan obyekt ustida ishlashni davom ettiradi.

Buning uchun bizga ikki narsa kerak:

  1. Funksiya turi sifatida klass nomini va `&` (reference) belgisini yozish.



  2. Funksiya oxirida `return *this;` (mening o'zimni qaytar) deb yozish.



### Kod misolida tushunish:
    
    
    #include <iostream>
    #include <string>
    using namespace std;
    
    class Robot {
    private:
        string name;
        int power;
    
    public:
        // E'tibor bering: Robot& - bu klass turidagi silka qaytaradi
        Robot& setName(string name) {
            this->name = name;
            return *this; // Obyektning o'zini qaytaryapmiz
        }
    
        Robot& setPower(int power) {
            this->power = power;
            return *this; // Obyektning o'zini qaytaryapmiz
        }
    
        void info() {
            cout << name << " quvvati: " << power << "%" << endl;
        }
    };
    
    int main() {
        Robot bot;
        
        // Zanjir hosil qilamiz:
        bot.setName("Optimus").setPower(95).info();
    
        return 0;
    }

### Nima uchun `this`?

  * `this` — bu obyektning **manzili** (ko'rsatkich).



  * `*this` — bu o'sha manzildagi **obyektning o 'zi**.



💡

`return *this;` — bu "Men o'zimni qaytarayapman" degan ma'noni anglatadi. Shunday qilib, keyingi metod ham xuddi shu obyekt ustida ishlashni davom ettira oladi.
