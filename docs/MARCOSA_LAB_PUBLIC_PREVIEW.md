# MARCOSA LAB — technical preview / техническая демонстрация

**14 December 2026 · Research and development only. No live public testnet, mainnet, token sale or real-money settlement.**

MARCOSA is developing an independent blockchain-based protocol for verifiable service transactions. The first proposed utility is computation and data storage. This document reports the project's own laboratory evidence; it is not an independent audit, an investment offer, or a claim that the system is ready for public financial use.

## Reported laboratory results

| Measurement | Result |
|---|---:|
| Historical state height | 942 |
| Signed anchor height | 943 |
| Historical native replay | 942/942 state and result roots matched |
| Historical positive balance records | 13 |
| Historical sum of balances | 21,000 MARC-LAB |
| Historical transaction outcomes | 6 successful, 1 rejected |
| Candidate state-schema/commit/reopen exam | 4/4 |
| Historical test service requests linked to transactions | 2 |

The historical supply is 21,000,000,000,000,000 atomic units (12 decimal places). This is a verified historical snapshot in the project’s own laboratory review, not certification of a permanent issuance cap. The exact candidate is not admitted for deployment. Original test evidence is retained for authorized review; it is not included in this public repository.

The two historical service references concern computation (block 60, 0.001 MARC-LAB) and storage (block 69, 0.002 MARC-LAB). They are not new service orders or evidence of current payment processing.

MARC-LAB is a test-only asset. No purchase, redemption right, promised price, yield, public allocation or real-money transfer is offered.

## Independent reviewers and prospective node operators

The project seeks voluntary, genuinely independent technical review and prospective testnet operators. Participation is not a request for money, access credentials or private keys.

A reviewer should:
1. Agree on the exact candidate release and authorized source bundle; verify its source, dependencies, toolchain, build flags and manifests.
2. Reproduce the build on infrastructure controlled independently of the project owner. Report mismatches and negative findings.
3. Examine all issuance, burn, authority, upgrade, migration, callback and recovery paths. Verify that every supported state transition preserves the declared monetary rules; do not infer a universal invariant from four positive/negative runtime cases.
4. Independently verify historical state and transaction proofs, and review the wallet, authorization and settlement boundaries.
5. Produce a scoped, authenticated review with exact release identifiers, reproducible findings, unresolved limitations and remediation requirements.

A prospective operator must control their own infrastructure and keys, receive explicit testnet admission, and agree to versioning, failure/recovery and incident procedures. Multiple servers controlled by a single owner do not demonstrate decentralization.

Contact the project maintainers through the repository's existing channels to agree on scope and evidence access. Do not send private keys, credentials, personal records or payments in public discussion.

## Release gates

- **Public technical preview:** this document, explicitly historical and informational.
- **Closed laboratory settlement:** admit the exact candidate through existing governance; confirm current state, independent review, device-bound transaction approval, exact-byte wallet signing and original journal reconciliation. Complete a new test-only transfer and service settlement with verifiable receipts.
- **Public testnet:** a separately approved release, independent operator participation, public-only connection instructions, test asset rules, safe distribution, explorer, versioning and incident procedures. Validate availability, finality, fault recovery and wallet operation before inviting general users.
- **Mainnet:** separate technical, security, economic, legal and operational acceptance. No mainnet launch or sale has been authorized.

No RPC endpoints, seed nodes, genesis download, wallet installation instructions or public source-to-binary certification are asserted here: none has been admitted for a new public testnet.

---

## Русский

MARCOSA разрабатывает независимый блокчейн-протокол проверяемых расчётов за услуги. Первые предполагаемые направления — вычисления и хранение данных.

На 14 декабря 2026 г. по собственной лабораторной проверке проекта: 942/942 совпадающих корней исторического воспроизведения, 13 положительных остатков общей суммой 21 000 MARC-LAB, 7 исторических транзакций (6 успешных, 1 отклонённая), 4/4 нативных испытаний кандидата и 2 исторические заявки, сопоставленные с транзакциями.

Это результаты закрытой исторической лаборатории, а не работающий публичный testnet или независимый аудит. Ограничение будущей эмиссии во всех путях исполнения пока не сертифицировано. MARC-LAB — исключительно тестовая единица без продажи, обещанной цены или права выкупа.

Приглашаем независимых разработчиков, аудиторов и будущих операторов узлов согласовать проверку с сопровождающими проекта. Требуются самостоятельная воспроизводимая сборка точного релиза, аудит денежных инвариантов, восстановления и полномочий, подлинные результаты проверки и раздельное управление узлами. Доступ к оригинальным материалам предоставляется только после согласования состава и разрешений. Никому не передавайте закрытые ключи, пароли или деньги.

До публичного testnet обязательны отдельный допуск, актуальный источник состояния, рабочий кошелёк, подтверждение операций, исходный журнал расчётов и новый сквозной лабораторный платёж. Mainnet и операции с реальными средствами требуют отдельной приёмки.

**Статус: публичные технические сведения. Не запуск сети.**
