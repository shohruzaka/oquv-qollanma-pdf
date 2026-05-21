# 8-bob. Merosxo‘rlik tushunchasi. Kodni qayta ishlatish (Reusability).

C++ dasturlash tilida **merosxo'rlik (inheritance)** — bu bir klassning boshqa klassning xususiyatlari va metodlarini o'zlashtirishi imkonini beradigan mexanizm hisoblanadi. Bu OOP (Object Oriented Programming) ning asosiy tamoyillaridan biri bo'lib, u **kodni qayta ishlatish (code reuse)** va klasslar o'rtasida mantiqiy ierarxiya yaratish imkonini beradi.

Oddiy qilib aytganda, yangi klass yaratishda hamma narsani boshidan yozish shart emas. Agar oldindan yaratilgan klass sizga kerakli funksionallikni allaqachon bajarayotgan bo'lsa, yangi klass o'sha klassdan **meros olishi** mumkin.

Bu jarayonda ikki asosiy tushuncha mavjud:
*   **Base class (bazaviy klass)** — xususiyatlari meros qilib olinadigan "ota" klass.
*   **Derived class (hosila klass)** — bazaviy klassdan meros oladigan "farzand" klass.

---

## 1. Merosxo'rlik nima uchun kerak?

### 1.1. U dasturlashdagi qanday asosiy muammolarni hal qiladi?

1.  **Kodni qayta ishlatish (Code Reusability):** Har bir obyekt uchun bir xil kodni qayta-qayta yozavermaslik uchun, umumiy xususiyatlar bitta asosiy sinfga jamlanadi. Boshqa sinflar esa shu kodni shunchaki meros qilib oladi.
2.  **Kod takrorlanishining oldini olish (DRY):** Faqat asosiy sinfdagi kodni o'zgartirish kifoya qiladi, bu esa butun tizim bo'ylab xatolar (bug) kelib chiqish ehtimolini kamaytiradi.
3.  **Mantiqiy ierarxiya:** Dastur arxitekturasini real hayotdagi obyektlar munosabatiga moslashtirishga yordam beradi. Masalan, "Mashina - bu Transport vositasi" (**is-a** munosabati).

### 1.2. Asosiy sinf va Hosila sinf

OOP da sinflar iyerarxiyasi daraxtsimon tuzilmani tashkil qiladi:

*   **Asosiy sinf (Base/Parent):** Umumiy bo'lgan xususiyatlar va metodlarni o'zida jamlagan "shablon". U o'zining "farzandlarini" bilmaydi.
*   **Hosila sinf (Derived/Child):** Ota sinfning barcha ruxsat etilgan a'zolarini tayyor holda oladi va o'zining o'ziga xos yangi xususiyatlarini qo'shadi.

---

## 2. C++ da merosxo'rlik sintaksisi

C++ da merosxo'rlik quyidagi ko'rinishda yoziladi:

```cpp
class HosilaKlass : ruxsat_darajasi OtaKlass {
    // Qo'shimcha a'zolar
};
```

### 2.1. Amaliy misol

Tasavvur qiling, sizda `Inson` va `Talaba` sinflari bor. Har bir talaba baribir inson hisoblanadi.

```cpp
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

    talaba1.malumotKorsat(); 
    talaba1.oqishJoyi();     

    return 0;
}
```

**🖥 Natija:**
```
Ismi: Aziz, Yoshi: 20
Aziz TATU da o'qiydi.
```

---

## 3. Ruxsat berish darajalari va meros olish turlari

### 3.1. Sinf a'zolarining ruxsat darajalari

Asosiy sinf ichida ma'lumotlar 3 xil darajada bo'lishi mumkin:
*   **public:** Hamma joydan murojaat qilish mumkin.
*   **private:** Faqat o'sha sinf ichidan murojaat qilinadi. Hosila sinf bunga **to'g'ridan-to'g'ri** kira olmaydi.
*   **protected:** Tashqaridan (main dan) yopiq, lekin **hosila sinflar ichidan** ochiq bo'ladi.

### 3.2. Meros olish turlari (Inheritance Mode)

| Ota sinfdagi a'zo | public meros bo'lganda | protected meros bo'lganda | private meros bo'lganda |
| :--- | :--- | :--- | :--- |
| **public** | public bo'lib qoladi | protected ga aylanadi | private ga aylanadi |
| **protected** | protected bo'lib qoladi | protected bo'lib qoladi | private ga aylanadi |
| **private** | Murojaat qilib bo'lmaydi | Murojaat qilib bo'lmaydi | Murojaat qilib bo'lmaydi |

> **💡 Eslatma:** Amaliyotda 95% hollarda **public** meros olish turidan foydalaniladi.

### 3.3. Amaliy kod misoli (`protected` qanday ishlaydi?)

```cpp
#include <iostream>
#include <string>
using namespace std;

class Shaxs {
private:
    string maxfiyParol; // Hosila sinf bunga to'g'ridan-to'g'ri kira OLMAYDI
protected:
    int yosh; // Hosila sinf kira oladi, lekin main() kira olmaydi
public:
    string ism;
    void parolOrnat(string p) { maxfiyParol = p; }
};

class Oqituvchi : public Shaxs {
public:
    void malumotKirit() {
        ism = "Alisher";   // OK (public)
        yosh = 35;         // OK (protected)
        // maxfiyParol = "123"; // XATO! (private)
        parolOrnat("12345"); // OK (public metod orqali)
    }
    void korsatish() {
        cout << "Ism: " << ism << ", Yosh: " << yosh << endl;
    }
};

int main() {
    Oqituvchi ustoz;
    ustoz.ism = "Vali"; // OK
    // ustoz.yosh = 40; // XATO! main() uchun protected a'zo yopiq.
    ustoz.malumotKirit();
    ustoz.korsatish();
    return 0;
}
```

---

## 4. Konstruktor va Destruktorlarning ishlash ketma-ketligi

Merosxo'rlik zanjirida ob'yektning hayot tsikli qat'iy qonuniyat asosida ishlaydi.

### 4.1. Konstruktorlarning ishlash tartibi (Yuqoridan pastga)
Hosila sinfdan obyekt yaratilganda:
1.  **Asosiy sinf (Base)** konstruktori ishga tushadi.
2.  **Hosila sinf (Derived)** konstruktori ishlaydi.
*Sababi: Hosila sinf tayyor bo'lishi uchun avval ota sinfdan kelgan qism poydevor sifatida tayyor bo'lishi kerak.*

### 4.2. Destruktorlarning ishlash tartibi (Pastdan yuqoriga)
Obyekt xotiradan o'chirilayotganda:
1.  **Hosila sinf (Derived)** destruktori ishlaydi.
2.  **Asosiy sinf (Base)** destruktori ishlaydi.

### 4.3. Muhim qoida: parametrli konstruktorlar
Agar ota sinf parametrli konstruktorga ega bo'lsa, uni hosila sinfning **initializer list** qismida chaqirish shart:

```cpp
class Asosiy {
public:
    Asosiy(int x) { cout << "Asosiy: " << x << endl; }
};

class Hosila : public Asosiy {
public:
    Hosila(int x, int y) : Asosiy(x) { 
        cout << "Hosila: " << y << endl; 
    }
};
```

---

## 5. Metodlarni qayta aniqlash (Method Overriding)

Hosila sinf ota sinfdagi metodni xuddi o'sha nom bilan qaytadan yozishi **Method Overriding** deb ataladi.

### 5.1. Asosiy sinfdagi asl metodga murojaat
Override qilingan metoddan ota sinfning metodini chaqirish uchun **Scope Resolution Operator (::)** ishlatiladi.

### 5.2. Amaliy kod misoli

```cpp
#include <iostream>
using namespace std;

class Hayvon {
public:
    void ovozChiqarish() { cout << "Hayvon ovozi..." << endl; }
};

class Kuchuk : public Hayvon {
public:
    // Method Overriding
    void ovozChiqarish() { cout << "Vov-vov!" << endl; }

    void otaOvoziniChaqir() {
        Hayvon::ovozChiqarish(); // Ota sinf metodini chaqirish
    }
};

int main() {
    Kuchuk oqtoy;
    oqtoy.ovozChiqarish();      // "Vov-vov!"
    oqtoy.otaOvoziniChaqir();   // "Hayvon ovozi..."
    return 0;
}
```

**🖥 Natija:**
```
Vov-vov!
Hayvon ovozi...
```

### 5.3. Muhim farq: Overloading va Overriding

*   **Overloading:** Bitta sinf ichida nomi bir xil, lekin **parametrlari har xil** bo'lgan metodlar.
*   **Overriding:** Ota va farzand sinflar o'rtasida nomi va **parametrlari aynan bir xil** bo'lgan metodni qayta yozish.
