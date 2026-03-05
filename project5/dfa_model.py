class DFA:
    def __init__(self, states, alphabet, transitions, start_state, accept_states):
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.start_state = start_state
        self.accept_states = accept_states
    
    def process_string(self, input_string):
        current_state = self.start_state
        for i, char in enumerate(input_string):
            # If character not in alphabet or no transition defined, go to reject state
            if char not in self.alphabet or (current_state, char) not in self.transitions:
                # Try to find a reject state (commonly named 'q_reject')
                if 'q_reject' in self.states:
                    current_state = 'q_reject'
                    # Continue processing remaining characters in reject state
                    for remaining_char in input_string[i+1:]:
                        if (current_state, remaining_char) not in self.transitions:
                            break
                        current_state = self.transitions[(current_state, remaining_char)]
                    break
                else:
                    return False, f"Character '{char}' not in alphabet or no transition defined"
            current_state = self.transitions[(current_state, char)]
        
        return current_state in self.accept_states, current_state