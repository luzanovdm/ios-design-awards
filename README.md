# iOS Design Awards

An independent design review skill for Codex and Claude Code. It covers UX audits, art direction, SwiftUI and UIKit implementation, and visual verification against mockups. Instructions are in Russian.

Как проверить, что из макета в приложение перешли все визуальные решения? Например, на обоих экранах есть сумма и график. В макете сумма заметно крупнее, подпись занимает одну строку, а до прокрутки видны два действия. Навык разбирает каждое из этих отличий и помогает проверить его на снимке работающего приложения.

Это независимый проект. Apple Design Awards служит ориентиром для сравнения. Оценки отражают мнение проверяющего.

## Установка

На macOS клонируйте репозиторий и выполните блок для своего агента. Если используете обоих, можно выполнить оба блока. Команды предполагают, что одноимённый навык ещё не установлен.

```sh
git clone https://github.com/luzanovdm/ios-design-awards.git
cd ios-design-awards

# Codex
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
ln -s "$PWD/skills/ios-design-awards" "${CODEX_HOME:-$HOME/.codex}/skills/ios-design-awards"

# Claude Code
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD/skills/ios-design-awards" "$HOME/.claude/skills/ios-design-awards"
```

Откройте новую сессию в проекте приложения. В Codex используйте `$ios-design-awards`, в Claude Code — `/ios-design-awards`. Для обновления достаточно выполнить `git pull --ff-only` в каталоге этого репозитория.

## Примеры запросов

**Аудит**

> $ios-design-awards Проведи полный аудит iOS-приложения. Разрешаю один симулятор и локальную Debug-сборку при необходимости. Используй тестовые данные. Подготовь 10 системных и 20 точечных рекомендаций. Код не меняй.

**Дизайн-план**

> $ios-design-awards Пересмотри рекомендации аудита. Подготовь полноразмерные макеты и прототип главного взаимодействия. Сравни каждый экран с исходником и доработай слабые места. Реализацию пока не начинай.

**Реализация**

> $ios-design-awards Реализуй согласованный план в приложении. Сверь каждый экран и состояние с последними макетами, исправь расхождения и покажи повторное сравнение.

**Только сверка**

> $ios-design-awards Сопоставь макеты с реализацией. Покажи, что потерялось при переносе, и перечисли неподтверждённые состояния. Без правок кода.

## Как устроена проверка

[Навык](skills/ios-design-awards/SKILL.md) связывает [аудит](skills/ios-design-awards/references/audit.md), [проектирование](skills/ios-design-awards/references/design.md) и [приёмку](skills/ios-design-awards/references/transfer.md). Для визуального прохода нужен доступ к приложению на Mac с Xcode и iOS Simulator. Для рецензии по готовым кадрам достаточно самих материалов.

Локальный [генератор галереи](skills/ios-design-awards/scripts/review.py) работает на Python 3.9+ без сторонних пакетов. Он сопоставляет список ожидаемых состояний с отметками проверяющего и показывает пропуски. Визуальное сходство оценивает проверяющий. [Примеры входных файлов и команда запуска](skills/ios-design-awards/references/transfer.md#реестр-доказательств) приведены в инструкции по приёмке.

Храните снимки, тестовые данные и отчёты вне публичного репозитория навыка.
