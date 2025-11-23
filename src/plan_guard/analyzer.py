import pandas as pd
import os
from .classifier import CommandClassifier, RiskLevel

class PlanAnalyzer:
    def __init__(self):
        self.classifier = CommandClassifier()

    def analyze_plan(self, input_path: str, output_path: str):
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Input file not found: {input_path}")

        print(f"Reading {input_path}...")
        try:
            df = pd.read_excel(input_path)
        except Exception as e:
            raise ValueError(f"Failed to read Excel file: {e}")

        # Check required columns
        required_cols = ['Command', 'ScriptContent', 'ConfigContent']
        # It's possible only one exists or both. The requirements say "Analysis Target: Command column, ScriptContent column"
        # We now also support 'ConfigContent' for docker-compose.yml, Makefile, etc.
        
        target_cols = [col for col in required_cols if col in df.columns]
        
        if not target_cols:
            print("Warning: None of 'Command', 'ScriptContent', 'ConfigContent' columns found. No analysis performed.")
            df['RISK_LEVEL'] = RiskLevel.SAFE
            df['TRIGGER_CMD'] = ''
            df.to_excel(output_path, index=False)
            return

        risk_levels = []
        trigger_cmds = []

        print("Analyzing rows...")
        for index, row in df.iterrows():
            row_risk = RiskLevel.SAFE
            row_trigger = None

            for col in target_cols:
                content = row[col]
                if pd.isna(content):
                    continue
                
                content = str(content)
                risk, trigger = self.classifier.analyze_text_block(content)

                # Update row max risk
                if risk == RiskLevel.DANGER:
                    row_risk = RiskLevel.DANGER
                    row_trigger = trigger
                    break # Stop checking other columns if DANGER found
                
                if risk == RiskLevel.WARN:
                    row_risk = RiskLevel.WARN
                    row_trigger = trigger
            
            risk_levels.append(row_risk)
            trigger_cmds.append(row_trigger if row_trigger else '')

        df['RISK_LEVEL'] = risk_levels
        df['TRIGGER_CMD'] = trigger_cmds

        print(f"Saving results to {output_path}...")
        df.to_excel(output_path, index=False)
        print("Done.")
