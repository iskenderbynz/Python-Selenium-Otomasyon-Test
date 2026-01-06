import re


class ScenarioEngine:
    STEP_MAP = [
        (re.compile(r'^(.+?) alanına "(.*)" yazılır$', re.IGNORECASE), "type"),
        (re.compile(r'^(.+?) id li butona tıklanır$', re.IGNORECASE), "click"),
        (re.compile(r'^beklenir ki url "(.*)" olur$', re.IGNORECASE), "assert_url"),
        (re.compile(r'^beklenir ki hata mesajı "(.*)" içerir$', re.IGNORECASE), "assert_error_contains"),
        (re.compile(r'^beklenir ki ürün sayısı (\d+) olur$', re.IGNORECASE), "assert_product_count"),
    ]

    def __init__(self, ui_actions):
        self.ui = ui_actions

    # 🔹 TÜM SENARYOLARI OKUR
    def load_scenarios(self, file_path):
        scenarios = {}
        current = None

        with open(file_path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()

                if not line:
                    continue

                if line.lower().startswith("@scenario:"):
                    current = line.split(":", 1)[1].strip()
                    scenarios[current] = []
                    continue

                if current is None:
                    raise Exception("Scenario tanımı olmadan adım yazılmış")

                scenarios[current].append(line)

        return scenarios

    # 🔹 TEK SENARYO ÇALIŞTIRIR
    def run_steps(self, steps):
        for step in steps:
            self._execute(step)

    # 🔹 TÜM SENARYOLARI ÇALIŞTIRIR
    def run_all(self, file_path):
        scenarios = self.load_scenarios(file_path)

        for name, steps in scenarios.items():
            self.run_steps(steps)

    def _execute(self, text):
        for pattern, action in self.STEP_MAP:
            match = pattern.match(text)
            if match:
                getattr(self.ui, action)(*match.groups())
                return

        raise Exception(f"Tanımsız adım: {text}")
