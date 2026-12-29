# Q-Table Representative Policy Analysis

| State Tuple     | State Description                                                                         | Best Learned Action   |   Q-Value |
|:----------------|:------------------------------------------------------------------------------------------|:----------------------|----------:|
| (0, 2, 0, 0, 0) | Dev: Within tolerance | Conf: High | DefectRisk: Low | Align: Good | Status: Initial      | PASS                  |     10    |
| (2, 2, 2, 0, 0) | Dev: Outside tolerance | Conf: High | DefectRisk: High | Align: Good | Status: Initial    | FAIL                  |     10    |
| (1, 1, 1, 0, 0) | Dev: Near tolerance | Conf: Medium | DefectRisk: Medium | Align: Good | Status: Initial   | PASS                  |     10    |
| (1, 1, 2, 0, 0) | Dev: Near tolerance | Conf: Medium | DefectRisk: High | Align: Good | Status: Initial     | FAIL                  |     10    |
| (2, 0, 0, 1, 0) | Dev: Outside tolerance | Conf: Low | DefectRisk: Low | Align: Poor | Status: Initial      | PASS                  |     10    |
| (0, 1, 1, 0, 0) | Dev: Within tolerance | Conf: Medium | DefectRisk: Medium | Align: Good | Status: Initial | FAIL                  |     10    |
| (0, 2, 0, 0, 1) | Dev: Within tolerance | Conf: High | DefectRisk: Low | Align: Good | Status: Basic Done   | PASS                  |      9.94 |
| (1, 2, 2, 0, 2) | Dev: Near tolerance | Conf: High | DefectRisk: High | Align: Good | Status: Detailed Done | FAIL                  |      1.9  |
