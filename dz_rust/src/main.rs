mod ledger;
mod models;

use std::env;
use std::io::{self, Write};

use ledger::Ledger;
use models::{AppError, Category, Reportable};

/// Выполняет текстовую команду над журналом транзакций.
fn execute_command(ledger: &mut Ledger, line: &str) -> Result<bool, AppError> {
    let trimmed = line.trim();
    if trimmed.is_empty() {
        return Ok(true);
    }

    let (cmd, rest) = match trimmed.split_once(' ') {
        Some((c, r)) => (c, r.trim()),
        None => (trimmed, ""),
    };

    match cmd.to_lowercase().as_str() {
        "add" => {
            let parts: Vec<&str> = rest.split(';').collect();
            if parts.len() != 3 {
                return Err(AppError::InvalidArguments(
                    "формат: add <название>;<сумма>;<категория>".to_string(),
                ));
            }
            let title = parts[0];
            let amount: f64 = parts[1]
                .trim()
                .parse()
                .map_err(|_| AppError::InvalidAmount(parts[1].trim().to_string()))?;
            let category: Category = parts[2].parse()?;
            let tx = ledger.add(title, amount, category)?;
            println!("Добавлено: {tx}");
        }
        "list" => {
            if ledger.all().is_empty() {
                println!("Журнал пуст.");
            } else {
                for tx in ledger.all() {
                    println!("{tx}");
                }
            }
        }
        "filter" => {
            let category: Category = rest.parse()?;
            let items = ledger.filter_by_category(&category);
            println!("Фильтр по категории '{category}': найдено {}", items.len());
            for tx in items {
                println!("  {tx}");
            }
        }
        "summary" => {
            println!("{}", ledger.format_report());
        }
        "exit" | "quit" => return Ok(false),
        _ => return Err(AppError::UnknownCommand(cmd.to_string())),
    }

    Ok(true)
}

fn run_demo() {
    println!("=== Учёт и анализ расходов (Rust, демонстрационный режим) ===");
    let mut ledger = Ledger::new();

    let script = [
        "add Продукты в супермаркете; 2450.50; Еда",
        "add Проездной на месяц; 2800; Транспорт",
        "add Аренда квартиры; 35000; Жильё",
        "add Кофе с собой; 290; Еда",
        "add Билеты в кино; 950; Развлечения",
        "add Подписка на облако; 399; Сервисы",
        "add Ошибочная запись; -100; Еда",
        "list",
        "filter Еда",
        "summary",
    ];

    for cmd in script {
        println!("\n> {cmd}");
        if let Err(err) = execute_command(&mut ledger, cmd) {
            println!("Ошибка (обработана безопасно): {err}");
        }
    }
}

fn main() {
    let args: Vec<String> = env::args().collect();

    if args.iter().any(|a| a == "--interactive") {
        println!("Интерактивный режим. Команды: add <название>;<сумма>;<категория>, list, filter <категория>, summary, exit");
        let mut ledger = Ledger::new();
        let stdin = io::stdin();
        loop {
            print!("\n> ");
            let _ = io::stdout().flush();
            let mut input = String::new();
            if stdin.read_line(&mut input).is_err() {
                break;
            }
            match execute_command(&mut ledger, &input) {
                Ok(true) => {}
                Ok(false) => break,
                Err(err) => println!("Ошибка: {err}"),
            }
        }
    } else {
        run_demo();
    }
}
