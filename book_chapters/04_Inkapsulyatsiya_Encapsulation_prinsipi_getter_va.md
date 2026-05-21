# 4-bob. Inkapsulyatsiya (Encapsulation) prinsipi. getter va setter funksiyalari.

## 1. Inkapsulyatsiya (Encapsulation)

### 1.1. Encapsulation tamoyili nima va nima uchun `private` tavsiya etiladi?

Dasturlashda **Encapsulation** — bu ma'lumotlarni va u ma'lumotlar bilan ishlovchi funksiyalarni bitta "qobiqqa" (klassga) o'rash hamda ularni tashqi aralashuvdan himoya qilishdir.

### Nima uchun `private` qilish kerak? (Hayotiy misol)

Tasavvur qiling, sizda **"Hamyon"** degan klass bor. Unda `int pul_miqdori` degan o'zgaruvchi bor.

*   Agar u `public` bo'lsa, istalgan odam (dasturning istalgan qismi) hamyoningizni ochib, ichidagi pulni o'zgartirishi mumkin.
*   Agar u `private` bo'lsa, unga hech kim to'g'ridan-to'g'ri tega olmaydi. Pul qo'shish yoki olish uchun faqat siz ruxsat bergan "tugmalar" (metodlar) orqali ishlashga majbur bo'ladi.

### `private` saqlashning 3 ta asosiy sababi:

1.  **Nazorat (Control):** Foydalanuvchi ma'lumotni noto'g'ri o'zgartirib qo'ymasligi uchun.
2.  **Xavfsizlik (Security):** Klassning ichki ishlash mexanizmini yashirasiz.
3.  **O'zgartirish osonligi (Flexibility):** Klass ichidagi o'zgaruvchi nomini o'zgartirsangiz ham, tashqi dunyo bunga bog'liq bo'lmaydi.

```cpp
class BankHisobi {
private:
    double balans; // Tashqaridan ko'rinmaydi

public:
    double getBalans() {
        return balans;
    }
};
```

---

## 2. Getter va Setter funksiyalari

**Getter** — bu `private` o'zgaruvchining qiymatini **faqat o'qish** uchun xizmat qiladigan funksiya.
**Setter** — bu `private` o'zgaruvchining qiymatini **o'zgartirish** uchun xizmat qiladigan funksiya.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Shaxs {
private:
    string ism; // Maxfiy o'zgaruvchi

public:
    // SETTER
    void setIsm(string n) {
        ism = n;
    }

    // GETTER
    string getIsm() {
        return ism;
    }
};

int main() {
    Shaxs odam;
    odam.setIsm("Ali"); 
    cout << "Ismi: " << odam.getIsm(); 
    return 0;
}
```

**🖥 Natija:**
```
Ismi: Ali
```

> **💡 Maslahat:** Setter funksiyasi ichida biz **nazorat** o'rnata olamiz. Masalan, ism bo'sh bo'lmasligini tekshirishimiz mumkin.

### 2.1. Ma'lumotlarni tekshirish (Validation)

Tasavvur qiling, bizda `User` klassi bor va uning yoshi hech qachon manfiy bo'lishi mumkin emas:

```cpp
#include <iostream>
using namespace std;

class User {
private:
    int yosh;

public:
    void setYosh(int y) {
        if (y >= 0 && y <= 150) { 
            yosh = y;
            cout << "Yosh muvaffaqiyatli saqlandi." << endl;
        } else {
            cout << "XATO: Noto'g'ri yosh kiritildi!" << endl;
        }
    }

    int getYosh() {
        return yosh;
    }
};

int main() {
    User prof;
    prof.setYosh(-5);  
    prof.setYosh(35);  
    return 0;
}
```

**🖥 Natija:**
```
XATO: Noto'g'ri yosh kiritildi!
Yosh muvaffaqiyatli saqlandi.
```

---

## 3. `this` ko'rsatkichi (pointer)

### 3.1. `this` nima?

`this` — bu **hozirgi vaqtda ishlayotgan obyektning xotiradagi manzili**.

> **💡 Eslatma:** `this` — bu obyektning o'z-o'ziga ishora qilishi. U har doim klassning **metodlari ichidagina** mavjud bo'ladi.

### 3.2. Ismlar to'qnashuvi (Naming Conflict)

Agar parametr nomi va atribut nomi bir xil bo'lsa, `this->` orqali ularni ajratamiz.

```cpp
class Talaba {
public:
    string ism;

    void setIsm(string ism) {
        // this->ism — bu klassning a'zosi
        // ism — bu funksiyaga kelgan parametr
        this->ism = ism; 
    }
};
```

### 3.3. Method Chaining — Metodlar zanjiri

Bu usul metodlarni xuddi zanjirdek bir-biriga ulab yuborish imkonini beradi.

**Zanjirli usul:**
```cpp
myRobot.setName("Titan").setVersion(2.0).setPower(100);
```

Buning uchun funksiya oxirida `return *this;` (mening o'zimni qaytar) deb yozish kerak.

```cpp
#include <iostream>
#include <string>
using namespace std;

class Robot {
private:
    string name;
    int power;

public:
    Robot& setName(string name) {
        this->name = name;
        return *this; 
    }

    Robot& setPower(int power) {
        this->power = power;
        return *this; 
    }

    void info() {
        cout << name << " quvvati: " << power << "%" << endl;
    }
};

int main() {
    Robot bot;
    bot.setName("Optimus").setPower(95).info();
    return 0;
}
```

**🖥 Natija:**
```
Optimus quvvati: 95%
```
