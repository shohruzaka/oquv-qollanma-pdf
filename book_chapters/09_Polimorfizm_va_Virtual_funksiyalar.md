# 9-bob. Polimorfizm va Virtual funksiyalar.

**Polimorfizm** termini yunoncha "poly" (ko‘p) va "morph" (shakl) so‘zlaridan tashkil topgan bo‘lib, "ko‘p shakllilik" ma’nosini anglatadi. Kompyuter fanlari va dasturlash metodologiyasida **polimorfizm** — bu turli tipli obyektlarga yagona interfeys orqali murojaat qilish imkoniyatidir.

Ilmiy nuqtai nazardan polimorfizm dasturiy ta’minotni yanada yuqori darajada **abstrakt** (ya’ni batafsil narsalarni yashiradigan) qiladi. Boshqacha aytganda, dasturning asosiy qismi “bu nima qilishi kerak”ni biladi, lekin “buni qanday amalga oshirish kerak” degan batafsil ichki mexanizmni bilishga majbur emas.

### 1.1. Eng muhim qismi — ajratish (Decoupling)

Polimorfizm tizimning qolgan qismini **obyektning aniq (konkret) realizatsiyasidan ajratib qo‘yadi**.

*   Dasturning bir qismi faqat **umumiy shartnoma** (interfeys) bilan ishlaydi.
*   Har xil obyektlar o‘zining ichki “qanday qilish” usulini o‘zi hal qiladi.
*   Natijada, siz biror joyni o‘zgartirsangiz, butun dastur buzilmaydi.

> **💡 Oddiy hayotiy misol:**
> Avtomobil haydashni tasavvur qiling. Siz faqat “gaz pedalini bosish”ni bilasiz (bu - yagona interfeys). Pedal ostida benzinli, elektr yoki gibrid dvigatel bo‘lsa ham, sizga farqi yo‘q - pedal bir xil ishlaydi. Bu yerda **polimorfizm** dvigatelning ichki tuzilishini sizdan ajratib qo‘yadi.

**Xulosa:** Polimorfizm kodni “qattiq bog‘lanish”dan qutqarib, uni **moslashuvchan va kengaytiriladigan** qiladi.

---

## 2. Polimorfizmning dasturlashdagi o‘rni va ahamiyati

Polimorfizm quyidagi strategik afzalliklarni taqdim etadi:
*   **Kodning qayta ishlatilishi (Reusability):** Umumiy interfeys yoziladi va u ko‘plab turli klasslar uchun xizmat qiladi.
*   **Ochiqlik/Yopiqlik tamoyili (Open/Closed Principle):** Tizim yangi funksionallik qo‘shish uchun ochiq, lekin mavjud kodni o‘zgartirish uchun yopiq bo‘ladi.
*   **Murakkablikni boshqarish:** Dasturchi "qanday bajarish" (implementation) haqida emas, balki "nima qilish" (interface) haqida qayg‘uradi.

### 2.1. Open/Closed Principle — batafsil tushuntirish

Bu tamoyil dasturlashdagi **SOLID** tamoyillarining ikkinchisi (O harfi) bo‘lib, zamonaviy dasturlashning eng muhim qoidalaridan biri hisoblanadi.

> **⚠️ Ta'rifi:** Dasturiy ta’minotning har qanday komponenti (class, modul, funksiya va h.k.) yangi funksiyalarni qo‘shish uchun **ochiq** bo‘lishi kerak, lekin mavjud kodni o‘zgartirish uchun **yopiq** bo‘lishi kerak.

---

## 3. Polimorfizmning tasnifi (Taxonomiyasi)

C++ tilida polimorfizm asosan ikki yirik guruhga bo‘linadi:

### 3.1. Statik Polimorfizm (Compile-time Polymorphism)

Statik polimorfizmda qaysi funksiya chaqirilishi **kompilyatsiya jarayonida** aniqlanadi. Bu "Erta bog‘lanish" (**Early Binding**) deb ham ataladi.
*   **Funksiyalarni qayta yuklash (Function Overloading)**
*   **Operatorlarni qayta yuklash (Operator Overloading)**
*   **Parametrik Polimorfizm (Templates)**

### 3.2. Dinamik Polimorfizm (Run-time Polymorphism)

Dinamik polimorfizmda qaysi funksiya bajarilishi dastur **ishlab turgan vaqtda (runtime)** obyektning haqiqiy turiga qarab aniqlanadi. Bu "Kech bog‘lanish" (**Late Binding**) deb ataladi va asosan **Virtual funksiyalar** yordamida amalga oshiriladi.

### 3.3. Statik va Dinamik polimorfizmning qiyosiy tahlili

| Xususiyat | Statik Polimorfizm | Dinamik Polimorfizm |
| :--- | :--- | :--- |
| **Bog'lanish vaqti** | Kompilyatsiya vaqtida | Dastur ijrosi (Runtime) vaqtida |
| **Mexanizm** | Overloading, Templates | Virtual functions, Inheritance |
| **Tezkorlik** | Yuqori | Bir oz pastroq (VTable lookup) |
| **Xotira sarfi** | Kamroq | Ko'proq (VTable va VPTR) |

---

## 4. Statik Polimorfizm (Kompilyatsiya vaqtidagi bog‘lanish)

### 4.1. Funksiyalarni qayta yuklash (Function Overloading)

```cpp
#include <iostream>
using namespace std;

class Hisoblagich {
public:
    int qoshish(int a, int b) { return a + b; }
    int qoshish(int a, int b, int c) { return a + b + c; }
    double qoshish(double a, double b) { return a + b; }
};
```
Kompilyator qaysi versiyani ishlatishni argumentlarga qarab **oldindan** bilib oladi.

### 4.2. Shablonlar (Templates)

```cpp
template <typename T>
T maksimal(T a, T b) {
    return (a > b) ? a : b;
}

// Ishlatilishi:
// maksimal(10, 20);   -> int nusxasi yaratiladi
// maksimal(5.5, 2.1); -> double nusxasi yaratiladi
```

---

## 5. Dinamik Polimorfizm va Vorislik (Inheritance)

Dinamik polimorfizm — bu dastur **ishlab turgan vaqtda** qaysi funksiya chaqirilishini aniqlashdir.

> **💡 Oltin qoida:** Asosiy klass (Base class) turidagi ko'rsatkich orqali uning istalgan hosilaviy klass (Derived class) obyektiga murojaat qilish mumkin.
> `User* u = new Student(); // Bu mutlaqo to'g'ri kod!`

### 5.1. Muammo: Nega bizga virtual funksiyalar kerak? (Erta bog'lanish muammosi)

```cpp
#include <iostream>
#include <string>
using namespace std;

class User {
public:
    void info() { cout << "Bu tizim foydalanuvchisi." << endl; }
};

class Student : public User {
public:
    void info() { cout << "Bu talaba. Bali: 4.5" << endl; }
};

int main() {
    User* userPtr;
    Student s;
    userPtr = &s; 

    userPtr->info(); // DIQQAT: "Bu tizim foydalanuvchisi" chiqadi!
    return 0;
}
```
**Nega?** Kompilyator ko'rsatkichning ichida **kim** turganiga emas, uning **turiga** (User) qarab `info()`ni chaqiradi. Buni **Early Binding** deyiladi.

---

## 6. Virtual funksiyalar — Polimorfizmning asosi

Dasturimiz ko'rsatkich ishora qilib turgan **haqiqiy obyektni** tanishi uchun bizga `virtual` funksiyalar kerak.

### 6.1. Muammoning yechimi (Amaliy kod)

```cpp
#include <iostream>
#include <string>
using namespace std;

class User {
public:
    virtual void info() { // Virtual kalit so'zi qo'shildi
        cout << "Bu umumiy tizim foydalanuvchisi." << endl;
    }
};

class Student : public User {
public:
    void info() override { // override - tahrir qilinayotganini bildiradi
        cout << "Bu talaba. Uning o'rtacha bali: 4.5" << endl;
    }
};

class Teacher : public User {
public:
    void info() override {
        cout << "Bu o'qituvchi. Fani: Ma'lumotlar tuzilmasi." << endl;
    }
};

int main() {
    User* u1 = new Student();
    User* u2 = new Teacher();

    u1->info(); // Natija: Bu talaba...
    u2->info(); // Natija: Bu o'qituvchi...
    return 0;
}
```

**🖥 Natija:**
```
Bu talaba. Uning o'rtacha bali: 4.5
Bu o'qituvchi. Fani: Ma'lumotlar tuzilmasi.
```

---

## 7. Ichki mexanizm: VTable va VPTR

### 7.1. VTable (Virtual Table) nima?
**VTable** — bu kompilyator tomonidan virtual funksiyalari bor har bir klass uchun yaratiladigan **statik jadval**. Unda virtual funksiyalarning xotiradagi manzillari saqlanadi.

### 7.2. VPTR (Virtual Pointer) nima?
**VPTR** — bu obyekt ichiga kompilyator tomonidan yashirincha qo'shib qo'yiladigan **ko'rsatkich**. U obyekt tegishli bo'lgan **VTable**'ga ishora qilib turadi.

> **🔍 Jarayon:** `u1->info()` chaqirilganda:
> 1. Obyekt ichidagi `vptr` o'qiladi.
> 2. `vptr` orqali `Student VTable` jadvaliga boriladi.
> 3. Jadvaldan `info()`ning haqiqiy manzili olinadi va bajariladi.

---

## 8. Virtual Destruktorlar

Obyektni o'chirishda xotira "sizib chiqishi" (Memory Leak) oldini olish uchun virtual destruktorlar shart.

### 8.1. Muammo va Yechim

Agar ota klass destruktori `virtual` bo'lmasa, `delete u;` buyrug'i farzand klass destruktorini ishlatmaydi.

```cpp
class User {
public:
    virtual ~User() { // Har doim destruktorni virtual qiling!
        cout << "User o'chirildi\n"; 
    }
};
```

---

## 9. Eng oddiy va amaliy misol: Shakllar (Shape)

```cpp
#include <iostream>
#include <vector>
#include <memory>

class Shakl {
public:
    virtual ~Shakl() = default;
    virtual void chiz() const = 0; // Sof virtual funksiya
    virtual double yuzaHisobla() const = 0;
};

class Doira : public Shakl {
    double radius;
public:
    Doira(double r) : radius(r) {}
    void chiz() const override { std::cout << "🟢 Doira chizildi\n"; }
    double yuzaHisobla() const override { return 3.14 * radius * radius; }
};

class Kvadrat : public Shakl {
    double tomon;
public:
    Kvadrat(double t) : tomon(t) {}
    void chiz() const override { std::cout << "🔲 Kvadrat chizildi\n"; }
    double yuzaHisobla() const override { return tomon * tomon; }
};

int main() {
    std::vector<std::unique_ptr<Shakl>> shakllar;
    shakllar.push_back(std::make_unique<Doira>(5.0));
    shakllar.push_back(std::make_unique<Kvadrat>(4.0));

    for (const auto& s : shakllar) {
        s->chiz();
        std::cout << "Yuza: " << s->yuzaHisobla() << "\n";
    }
    return 0;
}
```

**🖥 Natija:**
```
🟢 Doira chizildi
Yuza: 78.5
🔲 Kvadrat chizildi
Yuza: 16
```
