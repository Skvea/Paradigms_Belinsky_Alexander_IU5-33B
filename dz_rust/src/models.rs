use std::error::Error;
use std::fmt;
use std::str::FromStr;

#[derive(Debug, PartialEq)]
pub enum AppError {
    InvalidAmount(String),
    EmptyTitle,
    UnknownCommand(String),
    InvalidArguments(String),
}

impl fmt::Display for AppError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            AppError::InvalidAmount(raw) => {
                write!(f, "Некорректная сумма расхода: '{raw}' (ожидается число > 0)")
            }
            AppError::EmptyTitle => write!(f, "Название транзакции не может быть пустым"),
            AppError::UnknownCommand(cmd) => write!(f, "Неизвестная команда: '{cmd}'"),
            AppError::InvalidArguments(msg) => write!(f, "Ошибка аргументов: {msg}"),
        }
    }
}

impl Error for AppError {}

#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub enum Category {
    Food,
    Transport,
    Housing,
    Entertainment,
    Other(String),
}

impl FromStr for Category {
    type Err = AppError;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        let normalized = s.trim().to_lowercase();
        if normalized.is_empty() {
            return Err(AppError::InvalidArguments(
                "категория не может быть пустой".to_string(),
            ));
        }

        let category = match normalized.as_str() {
            "food" | "еда" => Category::Food,
            "transport" | "транспорт" => Category::Transport,
            "housing" | "жилье" | "жильё" => Category::Housing,
            "entertainment" | "развлечения" => Category::Entertainment,
            _ => Category::Other(s.trim().to_string()),
        };
        Ok(category)
    }
}

impl fmt::Display for Category {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Category::Food => write!(f, "Еда"),
            Category::Transport => write!(f, "Транспорт"),
            Category::Housing => write!(f, "Жильё"),
            Category::Entertainment => write!(f, "Развлечения"),
            Category::Other(name) => write!(f, "Другое ({name})"),
        }
    }
}

/// Типаж для формирования текстового отчёта.
pub trait Reportable {
    fn format_report(&self) -> String;
}

#[derive(Debug, Clone, PartialEq)]
pub struct Transaction {
    pub id: u32,
    pub title: String,
    pub amount: f64,
    pub category: Category,
}

impl Transaction {
    pub fn new(id: u32, title: &str, amount: f64, category: Category) -> Result<Self, AppError> {
        let trimmed = title.trim();
        if trimmed.is_empty() {
            return Err(AppError::EmptyTitle);
        }
        if !amount.is_finite() || amount <= 0.0 {
            return Err(AppError::InvalidAmount(amount.to_string()));
        }

        Ok(Self {
            id,
            title: trimmed.to_string(),
            amount,
            category,
        })
    }
}

impl fmt::Display for Transaction {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(
            f,
            "#{:<3} | {:<22} | {:>10.2} руб. | {}",
            self.id, self.title, self.amount, self.category
        )
    }
}
