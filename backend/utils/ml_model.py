import numpy as np

# We'll use a mock pre-trained model for demonstration purposes to avoid the complexity 
# of generating and saving a large pickle file, but we will structure it like a real scikit-learn model.
# In a real application, you would train a model and load it using joblib.load('model.pkl')

class MockPhishingModel:
    def __init__(self):
        # We simulate weights for logistic regression based on intuition:
        # Features order: [url_length, num_dots, is_https, has_suspicious_keywords, has_ip_address, has_at_symbol]
        self.weights = np.array([0.02, 0.5, -1.5, 2.0, 2.5, 3.0])
        self.bias = -2.0

    def predict_proba(self, features_dict):
        """
        Returns probability of being a phishing URL (Class 1).
        """
        # Extract features in the correct order
        x = np.array([
            features_dict.get('url_length', 0),
            features_dict.get('num_dots', 0),
            features_dict.get('is_https', 0),
            features_dict.get('has_suspicious_keywords', 0),
            features_dict.get('has_ip_address', 0),
            features_dict.get('has_at_symbol', 0)
        ])
        
        # Linear combination
        z = np.dot(x, self.weights) + self.bias
        
        # Sigmoid function for probability
        probability = 1 / (1 + np.exp(-z))
        
        # Cap probability between 0 and 1
        return min(max(probability, 0.0), 1.0)

# Instantiate a global model to be used by the app
phishing_model = MockPhishingModel()
