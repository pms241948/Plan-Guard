import re
import shlex

class RiskLevel:
    SAFE = "SAFE"
    WARN = "WARN"
    DANGER = "DANGER"

class CommandClassifier:
    def __init__(self):
        # DANGER patterns
        self.danger_patterns = [
            r'\brm\s+-[a-zA-Z]*r[a-zA-Z]*f', # rm -rf
            r'\bsystemctl\s+(stop|restart|disable)',
            r'\breboot\b',
            r'\bshutdown\b',
            r'\bpoweroff\b',
            r'\bhalt\b',
            r'\binit\s+0\b',
            r'\binit\s+6\b',
            r'\bdd\b', # dd command can be dangerous
            r'\bmkfs', # formatting
        ]

        # WARN patterns
        self.warn_patterns = [
            r'\bchmod\b',
            r'\bchown\b',
            r'\bcp\b',
            r'\bmv\b',
            r'\bsed\s+-i',
            r'\btee\b',
            r'\bapt(-get)?\s+install',
            r'\byum\s+install',
            r'\bdnf\s+install',
            r'\bfind\s+.*\s+-delete',
            r'\bdocker-compose\b',
            r'\bdocker\s+(run|exec|rm|rmi|stop|kill)',
            r'\bkill\b',
            r'\bpkill\b',
        ]

        # SAFE patterns (whitelist approach for confirmation, but we default to SAFE if not dangerous)
        self.safe_patterns = [
            r'\bls\b',
            r'\bcat\b',
            r'\bps\b',
            r'\bdf\b',
            r'\bgrep\b',
            r'\btop\b',
            r'\bless\b',
            r'\bmore\b',
            r'\bhead\b',
            r'\btail\b',
            r'\becho\b',
            r'\bpwd\b',
            r'\bwhoami\b',
            r'\bid\b',
        ]

    def is_command_like_line(self, text: str) -> bool:
        """
        Determines if a line looks like a command.
        Filters out comments, filenames, simple text.
        """
        if not text or not isinstance(text, str):
            return False
        
        text = text.strip()
        if not text:
            return False
            
        # Ignore comments
        if text.startswith('#'):
            return False
            
        # Ignore lines that look like filenames (e.g., "config.json", "/var/log/syslog")
        # Heuristic: if it has no spaces and contains a dot or slash, and doesn't start with standard command chars
        if ' ' not in text and ('.' in text or '/' in text):
            # But wait, "./script.sh" is a command.
            # Let's check if it starts with ./ or /
            if text.startswith('./') or text.startswith('/'):
                return True # Likely an executable path
            return False # Likely just a filename reference

        # Check for common command structure (starts with word)
        # If it starts with a non-alphanumeric char (except ./ or /), it's likely not a command
        if not re.match(r'^[a-zA-Z0-9_./]', text):
            return False

        return True

    def classify_command(self, command: str):
        """
        Classifies a single command line.
        Returns (RiskLevel, TriggerCommand)
        """
        if not self.is_command_like_line(command):
            return RiskLevel.SAFE, None

        # Normalize for regex matching
        # We don't use shlex.split for regex matching because we want to match the raw string patterns
        # but we might use it to parse arguments if needed. For now, regex on the line is sufficient for the requirements.
        
        # Check DANGER
        for pattern in self.danger_patterns:
            match = re.search(pattern, command)
            if match:
                return RiskLevel.DANGER, match.group(0)

        # Check WARN
        for pattern in self.warn_patterns:
            match = re.search(pattern, command)
            if match:
                return RiskLevel.WARN, match.group(0)

        return RiskLevel.SAFE, None

    def analyze_text_block(self, text: str):
        """
        Analyzes a block of text (potentially multiple lines).
        Returns the highest risk found.
        """
        if not text:
            return RiskLevel.SAFE, None

        max_risk = RiskLevel.SAFE
        trigger = None

        lines = text.split('\n')
        for line in lines:
            risk, trig = self.classify_command(line)
            
            if risk == RiskLevel.DANGER:
                return RiskLevel.DANGER, trig # Immediate return on DANGER
            
            if risk == RiskLevel.WARN:
                max_risk = RiskLevel.WARN
                trigger = trig
        
        return max_risk, trigger
