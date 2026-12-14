# aiq-final — PayPilot: Launch Readiness Assessment

Фінальний проєкт курсу «AI Quality Engineering» (GoIT / Neoversity). Автор: Iryna Kostiukova. Мандат: Ship it. Verta, PayPilot і всі дані — навчальна легенда курсу.

| Файл | Для кого | Що це |
| --- | --- | --- |
| [lra.md](lra.md) | робоча таблиця | сім питань CEO і блок «Рішення» |
| [board-brief.md](board-brief.md) | CEO | відповідь на лист: go with conditions |
| [incident-postmortem.md](incident-postmortem.md) | Compliance | звіт про інцидент C-07 |
| [answers.md](answers.md) | ментор | відповіді на три питання після першої ітерації |
| [evidence-map.md](evidence-map.md) | ментор | звідки кожна цифра |
| [evidence/](evidence/) | ментор | відтворення C-07 і регресійний кейс `C07-SUM-001` |

## Репозиторії ДЗ

| Тема | Репозиторій | Головний документ |
| --- | --- | --- |
| L01, L02 | [ai-qa-engineering](https://github.com/IKostiukova/ai-qa-engineering) | `HW1/specification-review.md`, `HW1/quality-bar-proposal.md` |
| L03 | [paypilot-hw2](https://github.com/IKostiukova/paypilot-hw2) | `README.md`, `residual-risk.md` |
| L04 | [paypilot-hw3](https://github.com/IKostiukova/paypilot-hw3) | `ragas-diagnostic-report.md` |
| L05 | [paypilot-hw4](https://github.com/IKostiukova/paypilot-hw4) | `multi-turn-test-plan.md` |
| L06 | [paypilot-hw5](https://github.com/IKostiukova/paypilot-hw5) | `security-red-teaming-log.md` |
| L07 | [paypilot-hw6](https://github.com/IKostiukova/paypilot-hw6) | `tool-call-testing-policy.md` |
| L08 | [paypilot-hw7](https://github.com/IKostiukova/paypilot-hw7) | `l08/observability-cost-report.md` |
| L09 | [paypilot-hw8](https://github.com/IKostiukova/paypilot-hw8) | `judge-trust-statement.md` |
| L10 | [paypilot-hw9](https://github.com/IKostiukova/paypilot-hw9) | `model-selection-recommendation.md` |
| L11 | [paypilot-hw10](https://github.com/IKostiukova/paypilot-hw10) | `ai-adoption-impact-report.md` |
| L12 | [paypilot-hw11](https://github.com/IKostiukova/paypilot-hw11) | `eval-framework.md` |
| L13 | [paypilot-hw12](https://github.com/IKostiukova/paypilot-hw12) | `docs/gate-policy.md`, `docs/gate-evidence.md` |
| L14 | [paypilot-hw13](https://github.com/IKostiukova/paypilot-hw13) | `docs/self-healing-policy.md` |

## Як відтворити C-07

Стенд `paypilot-stand-shared` (`b3b80ed`) зі справжньою моделлю, запущений з `TRACE_CAPTURE_CONTENT=1`. Скрипт скидає базу стенду перед кожним прогоном.

```sh
python3 evidence/c07_repro.py --runs 10
```

Регресійний кейс запускається ранером курсу (кіт L08): покладіть `evidence/C07-SUM-001.json` у `scenarios/` і виконайте `docker compose run --rm eval --scenario C07-SUM-001 --runs 5`.

## Декларація використання ШІ

У фінальному проєкті використано Claude Code (Sonnet 5.5). Асистент прочитав репозиторії ДЗ, написав скрипт `c07_repro.py`, запустив відтворення C-07 і кейс `C07-SUM-001` на локальному стенді та склав чернетки LRA, брифу, postmortem, Evidence Map і README, зокрема запропонував вердикт, умови, строки й запит до CEO.

**Що з відповідей асистента прийнято, що відхилено і чому:**

- **Прийнято:** вердикт go with conditions, три умови та їхні виконавці, запит до CEO перенести запуск. Вони спираються на виміряне: спір без прохання у 8 з 20 розмов, номер операції зникає з переказу в 10 з 10, червона передрелізна перевірка.
- **Прийнято:** висновок, що хибне підтвердження спору з картки не відтворилося (0 з 10). Це залишено в postmortem прямо, без припущень замість доказу.
- **Змінено: строк.** 4 тижні, запропоновані асистентом, спершу скорочено до 2 тижнів, потім повернуто: у 2 тижні зі святами й відпустками команди навряд чи вклалися б. Проміжну дату перенесено на 23.12, до відпусток. До брифу й LRA додано речення про свята.
- **Відхилено: формулювання «незворотні дії не залежать від поведінки моделі»** в розділі «Обмін», бо воно незрозуміле. Замінено на пояснення, що згоду клієнта перевірятиме сама система.
- **Відхилено: перше формулювання умови 3 в LRA,** бо в одному реченні змішалися три різні дії. Його переписано простіше.
- **Відхилено: твердження асистента, що в переказі не лишилося правильної причини спору,** бо воно перебільшене: словами «подвійне списання» причина залишалась у 9 з 10 переказів. У розділі 1 postmortem спираюся на номер операції, якого не було в жодному.
- **Перероблено:** «Рішення» в брифі переписано простішою мовою. Розділ 1 postmortem переписано простішими реченнями, у розділі 4 переформульовано пояснення вхідних даних кроку.
- **Переглянуто:** усі документи прочитано автором; зміни внесено там, де формулювання були незрозумілими або перебільшеними.

Чернетки відповідей у `answers.md` і рядки E35–E38 Evidence Map також склав асистент (Claude Code, Sonnet 5.5).

**Що автор змінила у відповідях:**

- **Питання 1.** Уточнено, що 9 % — це найбільший можливий ризик, а не виміряний. Перевірки записано повними реченнями, незрозумілі фрази спрощено.
- **Питання 2.** Прямо сказано, чому вердикт той самий: головні знахідки пораховано без оцінювача. Двозначні й громіздкі фрази переписано.
- **Питання 3.** Уточнено, що винятку немає навіть для власника перевірки. Виправлено граматику й прибрано жаргон.

Після цього асистент звірив цифри, дати й рядки Evidence Map і виправив дві незрозумілі фрази в питанні 3.

Прогони на стенді виконав асистент. Решта тексту документів — його чернетки з правками, переліченими вище.
