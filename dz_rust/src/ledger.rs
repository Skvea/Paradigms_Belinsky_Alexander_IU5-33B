use std::collections::HashMap;

use crate::models::{AppError, Category, Reportable, Transaction};

/// Журнал финансовых транзакций.
/// Владеет вектором транзакций Vec<Transaction>.
#[derive(Debug, Default)]
pub struct Ledger {
    transactions: Vec<Transaction>,
    next_id: u32,
}

impl Ledger {
    /// Создаёт пустой журнал транзакций.
    pub fn new() -> Self {
        Self {
            transactions: Vec::new(),
            next_id: 1,
        }
    }

    /// Добавляет новую транзакцию с автоматической генерацией id.
    /// Возвращает ссылку &Transaction или ошибку AppError.
    pub fn add(
        &mut self,
        title: &str,
        amount: f64,
        category: Category,
    ) -> Result<&Transaction, AppError> {
        let tx = Transaction::new(self.next_id, title, amount, category)?;
        self.next_id += 1;
        self.transactions.push(tx);
        // Безопасное получение ссылки на последний добавленный элемент
        Ok(self
            .transactions
            .last()
            .expect("элемент только что добавлен"))
    }

    /// Возвращает неизменяемый срез всех транзакций (заимствование без копирования).
    pub fn all(&self) -> &[Transaction] {
        &self.transactions
    }

    /// Фильтрует транзакции по категории с использованием итератора и замыкания.
    pub fn filter_by_category(&self, category: &Category) -> Vec<&Transaction> {
        self.transactions
            .iter()
            .filter(|tx| &tx.category == category)
            .collect()
    }

    ///  вычисляет общую сумму расходов с помощью функционального метода `.sum()`.
    pub fn total_amount(&self) -> f64 {
        self.transactions.iter().map(|tx| tx.amount).sum()
    }

    /// находит самую крупную транзакцию, возвращая Option<&Transaction>.
    pub fn max_transaction(&self) -> Option<&Transaction> {
        self.transactions
            .iter()
            .max_by(|a, b| a.amount.total_cmp(&b.amount))
    }

    /// Группирует расходы по категориям в HashMap<Category, f64>.
    pub fn totals_by_category(&self) -> HashMap<Category, f64> {
        let mut grouped: HashMap<Category, f64> = HashMap::new();
        for tx in &self.transactions {
            // entry API позволяет элегантно обновлять или вставлять значение
            *grouped.entry(tx.category.clone()).or_insert(0.0) += tx.amount;
        }
        grouped
    }
}

/// Реализация пользовательского типажа Reportable для журнала Ledger.
impl Reportable for Ledger {
    fn format_report(&self) -> String {
        let mut lines = Vec::new();
        lines.push(format!("Всего транзакций: {}", self.transactions.len()));
        lines.push(format!("Общая сумма: {:.2} руб.", self.total_amount()));

        if let Some(max_tx) = self.max_transaction() {
            lines.push(format!(
                "Самая крупная трата: {} ({:.2} руб.)",
                max_tx.title, max_tx.amount
            ));
        }

        // Сортируем категории по убыванию суммы для детерминированного вывода
        let mut by_cat: Vec<(Category, f64)> = self.totals_by_category().into_iter().collect();
        by_cat.sort_by(|a, b| b.1.total_cmp(&a.1));

        lines.push("Разбивка по категориям:".to_string());
        for (cat, sum) in by_cat {
            let pct = if self.total_amount() > 0.0 {
                (sum / self.total_amount()) * 100.0
            } else {
                0.0
            };
            lines.push(format!(
                "  - {:<18}: {:>10.2} руб. ({:.1}%)",
                cat.to_string(),
                sum,
                pct
            ));
        }

        lines.join("\n")
    }
}

/// Встроенный модуль модульного тестирования (запускается через `cargo test`).
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_add_and_total() {
        let mut ledger = Ledger::new();
        assert!(ledger.add("Кофе", 250.0, Category::Food).is_ok());
        assert!(ledger.add("Метро", 65.0, Category::Transport).is_ok());
        assert_eq!(ledger.all().len(), 2);
        assert!((ledger.total_amount() - 315.0).abs() < 1e-6);
    }

    #[test]
    fn test_validation_errors() {
        let mut ledger = Ledger::new();
        assert_eq!(
            ledger.add("   ", 100.0, Category::Food),
            Err(AppError::EmptyTitle)
        );
        assert_eq!(
            ledger.add("Обед", -50.0, Category::Food),
            Err(AppError::InvalidAmount("-50".to_string()))
        );
    }

    #[test]
    fn test_filter_and_max() {
        let mut ledger = Ledger::new();
        ledger.add("Обед", 540.0, Category::Food).unwrap();
        ledger.add("Кино", 700.0, Category::Entertainment).unwrap();
        ledger.add("Ужин", 890.0, Category::Food).unwrap();

        let food = ledger.filter_by_category(&Category::Food);
        assert_eq!(food.len(), 2);
        assert_eq!(
            ledger.max_transaction().map(|t| t.title.as_str()),
            Some("Ужин")
        );
    }
}
