# Rust Tokio 异步运行时入门实战：从零搭建高并发网络服务

你有没有遇到过这种情况：写了一个 Rust 网络服务，每来一个请求就开一个线程处理，结果并发一上来，内存直接爆了？这就是典型的阻塞 I/O 困境。今天我们用 Tokio 来解决它。

![异步编程概念图：多个任务在单线程上交替执行](images/img_01.svg)

## 为什么 Rust 需要异步？

先看一个最简单的阻塞场景。假设你要同时处理 1000 个 TCP 连接：

```rust
use std::net::TcpListener;
use std::thread;

fn main() {
    let listener = TcpListener::bind("127.0.0.1:8080").unwrap();

    for stream in listener.incoming() {
        let stream = stream.unwrap();
        // 每个连接开一个线程 —— 1000 个连接就是 1000 个线程
        thread::spawn(move || {
            handle_connection(stream);
        });
    }
}
```

每个线程默认占用 2-8MB 栈空间。1000 个线程就是 2-8GB 内存，光是栈就吃掉了。而且线程切换的开销也不小。

异步编程的思路完全不同：用少量线程（通常等于 CPU 核心数）处理大量并发任务。每个任务在等待 I/O 时主动让出执行权，让其他任务先跑。这就像餐厅服务员不会站在厨房门口等菜做好，而是先去招呼其他桌的客人。

## async/await 语法速览

Rust 的异步语法很直观。在函数前加 `async`，在需要等待的地方加 `.await`：

```rust
// 普通函数
fn fetch_data() -> String {
    // 阻塞等待
    let response = blocking_http_get("https://api.example.com/data");
    response.text()
}

// 异步函数
async fn fetch_data() -> String {
    // 非阻塞等待，等待期间其他任务可以执行
    let response = reqwest::get("https://api.example.com/data").await.unwrap();
    response.text().await.unwrap()
}
```

关键概念：`async fn` 返回的不是直接的结果，而是一个 `Future`。Future 就像一张"提货单"——它代表一个将来会完成的计算。只有当你 `.await` 它时，才会真正开始执行。

```rust
async fn hello() -> String {
    "Hello, async world!".to_string()
}

// 调用 hello() 不会执行函数体，只是创建了一个 Future
let future = hello();

// .await 才会真正执行
let result = future.await;
```

## Tokio 运行时核心概念

Rust 标准库只提供了 `Future` trait 的定义，但不包含运行时。你需要一个异步运行时来驱动 Future 执行，Tokio 是目前最主流的选择。

先在 `Cargo.toml` 里添加依赖：

```toml
[dependencies]
tokio = { version = "1", features = ["full"] }
```

![Tokio 运行时架构：调度器、任务队列、I/O 驱动的关系](images/img_02.svg)

### 启动运行时

最简单的方式是用 `#[tokio::main]` 宏：

```rust
#[tokio::main]
async fn main() {
    println!("Hello from Tokio!");
}
```

这个宏展开后等价于：

```rust
fn main() {
    let rt = tokio::runtime::Runtime::new().unwrap();
    rt.block_on(async {
        println!("Hello from Tokio!");
    });
}
```

### 用 spawn 创建并发任务

`tokio::spawn` 是创建并发任务的核心 API：

```rust
use tokio::time::{sleep, Duration};

#[tokio::main]
async fn main() {
    // 启动三个并发任务
    let task1 = tokio::spawn(async {
        sleep(Duration::from_secs(1)).await;
        println!("任务 1 完成");
        1
    });

    let task2 = tokio::spawn(async {
        sleep(Duration::from_secs(2)).await;
        println!("任务 2 完成");
        2
    });

    let task3 = tokio::spawn(async {
        sleep(Duration::from_secs(1)).await;
        println!("任务 3 完成");
        3
    });

    // 等待所有任务完成
    let (r1, r2, r3) = tokio::join!(task1, task2, task3);
    println!("结果: {:?}, {:?}, {:?}", r1, r2, r3);
}
```

三个任务总共只需要约 2 秒（而不是 4 秒），因为它们是并发执行的。

### 用 channel 在任务间通信

任务之间需要传递数据时，用 Tokio 提供的 channel：

```rust
use tokio::sync::mpsc;

#[tokio::main]
async fn main() {
    // 创建一个容量为 32 的通道
    let (tx, mut rx) = mpsc::channel(32);

    // 生产者任务
    let producer = tokio::spawn(async move {
        for i in 0..5 {
            tx.send(format!("消息 {}", i)).await.unwrap();
        }
    });

    // 消费者任务
    let consumer = tokio::spawn(async move {
        while let Some(msg) = rx.recv().await {
            println!("收到: {}", msg);
        }
    });

    let _ = tokio::join!(producer, consumer);
}
```

## 实战：用 Tokio 写一个并发 TCP Echo Server

把前面学的串起来，写一个能处理大量并发连接的 echo server：

```rust
use tokio::net::TcpListener;
use tokio::io::{AsyncReadExt, AsyncWriteExt};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let listener = TcpListener::bind("127.0.0.1:8080").await?;
    println!("Echo server 启动，监听 127.0.0.1:8080");

    loop {
        // 异步等待新连接
        let (mut socket, addr) = listener.accept().await?;
        println!("新连接: {}", addr);

        // 为每个连接 spawn 一个任务（不是线程！）
        tokio::spawn(async move {
            let mut buf = [0; 1024];

            loop {
                // 异步读取数据
                let n = match socket.read(&mut buf).await {
                    Ok(0) => {
                        println!("连接关闭: {}", addr);
                        return;
                    }
                    Ok(n) => n,
                    Err(e) => {
                        eprintln!("读取错误: {}", e);
                        return;
                    }
                };

                // 异步写回数据
                if let Err(e) = socket.write_all(&buf[..n]).await {
                    eprintln!("写入错误: {}", e);
                    return;
                }
            }
        });
    }
}
```

对比开头的阻塞版本：这里用 `tokio::spawn` 替代了 `thread::spawn`，每个任务只占几百字节内存。处理 10000 个并发连接也毫无压力。

![性能对比：线程模型 vs 异步模型在不同并发数下的内存占用](images/img_03.svg)

## 常见坑与最佳实践

### 坑 1：在 async 里调用阻塞操作

```rust
// ❌ 错误：阻塞操作会卡住整个运行时线程
async fn bad_example() {
    std::thread::sleep(std::time::Duration::from_secs(5)); // 阻塞！
}

// ✅ 正确：用 tokio::task::spawn_blocking 包装
async fn good_example() {
    tokio::task::spawn_blocking(|| {
        std::thread::sleep(std::time::Duration::from_secs(5));
    }).await.unwrap();
}
```

### 坑 2：Send 约束

`tokio::spawn` 要求 Future 是 `Send` 的（因为任务可能在不同线程间迁移）。如果你用了 `Rc`、`RefCell` 这些非 Send 类型，编译器会报错：

```rust
// ❌ Rc 不是 Send
use std::rc::Rc;
let data = Rc::new(42);
tokio::spawn(async move {
    println!("{}", data);
});

// ✅ 用 Arc 替代
use std::sync::Arc;
let data = Arc::new(42);
tokio::spawn(async move {
    println!("{}", data);
});
```

### 坑 3：错误处理

推荐用 `anyhow` 简化异步代码的错误处理：

```rust
use anyhow::Result;

async fn fetch_and_process() -> Result<String> {
    let response = reqwest::get("https://api.example.com/data").await?;
    let text = response.text().await?;
    Ok(text.to_uppercase())
}
```

## 总结

今天我们从"为什么需要异步"出发，学习了 Rust 的 async/await 语法、Tokio 运行时的核心概念，最后写了一个能处理大量并发连接的 echo server。核心要点：

1. 异步不是多线程，而是用少量线程高效处理大量 I/O 任务
2. `async fn` 返回 Future，`.await` 驱动执行
3. `tokio::spawn` 创建并发任务，`channel` 在任务间通信
4. 避免在 async 里做阻塞操作，注意 Send 约束

下一步建议：试着把 echo server 改成一个简单的 HTTP server，或者用 `axum` 框架快速搭建一个 REST API。Tokio 生态非常丰富，`hyper`、`axum`、`tonic` 都是基于它构建的。
