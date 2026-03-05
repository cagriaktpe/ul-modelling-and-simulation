from dfa_model import DFA
from graphviz import Digraph

class EmailValidatorDFA:
    def __init__(self):
        self.unified_dfa = self.create_unified_dfa()
    
    def create_unified_dfa(self):
        """
        Unified DFA for email validation: name@string1.string2
        - NAME: must start with letter, contain at least one digit or underscore
        - STRING1: non-empty, letters are placed before digits
          (can be: only letters, only digits, or letters followed by digits)
        - STRING2: must be exactly "rec", "ec", or "rem"
        """
        
        # Define all possible characters we might encounter
        letters = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
        digits = set('0123456789')
        underscore = {'_'}
        at_symbol = {'@'}
        dot_symbol = {'.'}
        
        # Alphabet includes all valid characters
        alphabet = letters | digits | underscore | at_symbol | dot_symbol
        
        # State definitions:
        # q0: start, expecting first letter of NAME
        # q1: in NAME, saw only letters so far
        # q2: in NAME, saw at least one digit/underscore (NAME valid)
        # q4: saw @, expecting first character of STRING1 (letter or digit)
        # q5: in STRING1, reading letters (can transition to digits or dot)
        # q6: in STRING1, reading digits (can only continue with digits or dot)
        # q8: saw ., expecting 'r' or 'e' for STRING2
        # q9: STRING2 path - saw 'e', expecting 'c' for "ec"
        # q10: STRING2 path - saw 'r', expecting 'e' for "rec"/"rem"
        # q11: STRING2 path - saw "re", expecting 'c' or 'm'
        # q_accept: email is valid
        # q_reject: reject state for invalid inputs
        
        states = ['q0', 'q1', 'q2', 'q4', 'q5', 'q6', 'q8', 'q9', 'q10', 'q11', 'q_accept', 'q_reject']
        transitions = {}
        
        # Phase 1: NAME validation
        # q0: must start with a letter
        for char in letters:
            transitions[('q0', char)] = 'q1'
        for char in digits | underscore | at_symbol | dot_symbol:
            transitions[('q0', char)] = 'q_reject'
        
        # q1: saw letters only in NAME
        for char in letters:
            transitions[('q1', char)] = 'q1'
        for char in digits | underscore:
            transitions[('q1', char)] = 'q2'  # Now NAME is valid
        transitions[('q1', '@')] = 'q_reject'  # No digit/underscore yet
        transitions[('q1', '.')] = 'q_reject'
        
        # q2: NAME is valid (has digit/underscore)
        for char in letters | digits | underscore:
            transitions[('q2', char)] = 'q2'
        transitions[('q2', '@')] = 'q4'  # Move to STRING1 start
        transitions[('q2', '.')] = 'q_reject'
        
        # Phase 2: STRING1 validation
        # q4: expecting first character of STRING1 (can be letter or digit)
        for char in letters:
            transitions[('q4', char)] = 'q5'  # Start with letters
        for char in digits:
            transitions[('q4', char)] = 'q6'  # Start with digits
        for char in underscore | at_symbol | dot_symbol:
            transitions[('q4', char)] = 'q_reject'
        
        # q5: reading letters in STRING1
        for char in letters:
            transitions[('q5', char)] = 'q5'
        for char in digits:
            transitions[('q5', char)] = 'q6'  # Move to digit part
        for char in underscore | at_symbol:
            transitions[('q5', char)] = 'q_reject'
        transitions[('q5', '.')] = 'q8'  # Can go to STRING2 after letters
        
        # q6: reading digits in STRING1
        for char in digits:
            transitions[('q6', char)] = 'q6'
        transitions[('q6', '.')] = 'q8'  # Move to STRING2
        for char in letters | underscore | at_symbol:
            transitions[('q6', char)] = 'q_reject'  # No letters after digits
        
        # Phase 3: STRING2 validation ("rec", "ec", or "rem")
        # q8: expecting 'r' or 'e' to start STRING2
        transitions[('q8', 'r')] = 'q10'  # Start "rec" or "rem"
        transitions[('q8', 'e')] = 'q9'   # Start "ec"
        for char in (letters - {'r', 'e'}) | digits | underscore | at_symbol | dot_symbol:
            transitions[('q8', char)] = 'q_reject'
        
        # q9: saw 'e', expecting 'c' for "ec"
        transitions[('q9', 'c')] = 'q_accept'
        for char in (letters - {'c'}) | digits | underscore | at_symbol | dot_symbol:
            transitions[('q9', char)] = 'q_reject'
        
        # q10: saw 'r', expecting 'e' for "rec"/"rem"
        transitions[('q10', 'e')] = 'q11'
        for char in (letters - {'e'}) | digits | underscore | at_symbol | dot_symbol:
            transitions[('q10', char)] = 'q_reject'
        
        # q11: saw "re", expecting 'c' for "rec" or 'm' for "rem"
        transitions[('q11', 'c')] = 'q_accept'
        transitions[('q11', 'm')] = 'q_accept'
        for char in (letters - {'c', 'm'}) | digits | underscore | at_symbol | dot_symbol:
            transitions[('q11', char)] = 'q_reject'
        
        # q_accept: valid email, no more characters allowed
        for char in alphabet:
            transitions[('q_accept', char)] = 'q_reject'
        
        # q_reject: reject state, all characters stay in reject
        for char in alphabet:
            transitions[('q_reject', char)] = 'q_reject'
        
        return DFA(states, alphabet, transitions, 'q0', ['q_accept'])
    
    def validate_email(self, email):
        # Use the unified DFA to validate the entire email
        valid, final_state = self.unified_dfa.process_string(email)
        
        if valid:
            return True, "Email is valid"
        else:
            return False, f"Email is invalid (final state: {final_state})"
    
