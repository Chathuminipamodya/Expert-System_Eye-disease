"""
Eye Disease Expert System - Enhanced Knowledge Base with Partial Matching
Includes fuzzy matching for better diagnosis coverage
"""

from experta import *
import json

class EyeDisease(Fact):
    """Fact to represent symptoms and patient information"""
    pass

class EyeDiseaseExpertSystem(KnowledgeEngine):
    
    def __init__(self):
        super().__init__()
        self.diagnosis_results = []
        self.symptom_scores = {}
        
    @DefFacts()
    def initial_facts(self):
        yield Fact(action="diagnose")
    
    # ==================== CONJUNCTIVITIS (PINK EYE) ====================
    @Rule(
        Fact(action="diagnose"),
        OR(
            AND(
                EyeDisease(redness=True),
                EyeDisease(discharge=True),
                EyeDisease(itching=True)
            ),
            AND(
                EyeDisease(redness=True),
                EyeDisease(watery_eyes=True),
                EyeDisease(crusty_eyelids=True)
            )
        ),
        salience=100
    )
    def conjunctivitis_rule(self):
        self.diagnosis_results.append({
            'disease': 'Conjunctivitis (Pink Eye)',
            'confidence': 'High (85-90%)',
            'severity': 'Moderate',
            'description': 'Inflammation of the conjunctiva, the thin clear tissue covering the white part of the eye.',
            'causes': 'Viral or bacterial infection, allergens, or irritants',
            'treatment': [
                'Apply warm compresses to the eyes',
                'Use antibiotic eye drops if bacterial (consult doctor)',
                'Avoid touching or rubbing eyes',
                'Practice good hand hygiene',
                'Avoid sharing towels or pillowcases'
            ],
            'urgency': '⚠️ See doctor within 2-3 days if symptoms worsen'
        })
        self.declare(Fact(diagnosed=True))
    
    # Partial match for Conjunctivitis
    @Rule(
        Fact(action="diagnose"),
        EyeDisease(redness=True),
        OR(
            EyeDisease(discharge=True),
            EyeDisease(watery_eyes=True),
            EyeDisease(itching=True)
        ),
        NOT(Fact(diagnosed=True)),
        salience=50
    )
    def conjunctivitis_partial(self):
        self.diagnosis_results.append({
            'disease': 'Possible Conjunctivitis (Pink Eye)',
            'confidence': 'Medium (60-70%)',
            'severity': 'Moderate',
            'description': 'Symptoms suggest possible inflammation of the conjunctiva.',
            'causes': 'Viral or bacterial infection, allergens, or irritants',
            'treatment': [
                'Monitor symptoms for 24-48 hours',
                'Apply warm compresses to the eyes',
                'Avoid touching or rubbing eyes',
                'If symptoms worsen, consult doctor for proper diagnosis',
                'Practice good hand hygiene'
            ],
            'urgency': '⚠️ Monitor closely, see doctor if symptoms persist or worsen'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== CATARACTS ====================
    @Rule(
        Fact(action="diagnose"),
        EyeDisease(blurred_vision=True),
        EyeDisease(age=P(lambda x: x >= 50)),
        OR(
            EyeDisease(light_sensitivity=True),
            EyeDisease(night_vision_problems=True),
            EyeDisease(faded_colors=True)
        ),
        salience=100
    )
    def cataracts_rule(self):
        self.diagnosis_results.append({
            'disease': 'Cataracts',
            'confidence': 'High (80-85%)',
            'severity': 'Moderate to Severe',
            'description': 'Clouding of the eye\'s natural lens, most commonly related to aging.',
            'causes': 'Aging, diabetes, prolonged UV exposure, smoking',
            'treatment': [
                'Early stages: Stronger prescription glasses',
                'Brighter lighting for reading',
                'Anti-glare sunglasses',
                'Surgical removal if vision significantly impaired',
                'Consult ophthalmologist for evaluation'
            ],
            'urgency': '📋 Schedule appointment with ophthalmologist within 1-2 weeks'
        })
        self.declare(Fact(diagnosed=True))
    
    # Partial match for Cataracts
    @Rule(
        Fact(action="diagnose"),
        EyeDisease(age=P(lambda x: x >= 50)),
        EyeDisease(blurred_vision=True),
        NOT(Fact(diagnosed=True)),
        salience=50
    )
    def cataracts_partial(self):
        self.diagnosis_results.append({
            'disease': 'Possible Age-Related Vision Changes (Cataracts or Presbyopia)',
            'confidence': 'Medium (55-65%)',
            'severity': 'Moderate',
            'description': 'Age-related vision changes are common after 50, including cataracts.',
            'causes': 'Natural aging process, may include cataracts or presbyopia',
            'treatment': [
                'Schedule comprehensive eye examination',
                'Update prescription glasses if needed',
                'Ensure adequate lighting for reading',
                'Consider anti-glare sunglasses',
                'Annual eye check-ups recommended'
            ],
            'urgency': '📋 Schedule eye examination within 2-4 weeks'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== GLAUCOMA ====================
    @Rule(
        Fact(action="diagnose"),
        OR(
            AND(
                EyeDisease(eye_pain=True),
                EyeDisease(vision_loss=True),
                EyeDisease(headache=True)
            ),
            AND(
                EyeDisease(peripheral_vision_loss=True),
                EyeDisease(age=P(lambda x: x >= 40))
            ),
            AND(
                EyeDisease(blurred_vision=True),
                EyeDisease(halos_around_lights=True),
                EyeDisease(eye_pain=True)
            )
        ),
        salience=100
    )
    def glaucoma_rule(self):
        self.diagnosis_results.append({
            'disease': 'Glaucoma',
            'confidence': 'Medium-High (75-80%)',
            'severity': 'SEVERE - URGENT',
            'description': 'Group of eye conditions that damage the optic nerve, often due to high eye pressure.',
            'causes': 'Increased intraocular pressure, family history, age',
            'treatment': [
                '🚨 SEEK IMMEDIATE MEDICAL ATTENTION',
                'Prescription eye drops to reduce pressure',
                'Laser treatment or surgery may be required',
                'Regular monitoring by ophthalmologist',
                'Cannot be reversed, but progression can be slowed'
            ],
            'urgency': '🚨 URGENT - See ophthalmologist IMMEDIATELY or go to ER'
        })
        self.declare(Fact(diagnosed=True))
    
    # Partial match for Glaucoma
    @Rule(
        Fact(action="diagnose"),
        OR(
            EyeDisease(peripheral_vision_loss=True),
            AND(
                EyeDisease(eye_pain=True),
                EyeDisease(halos_around_lights=True)
            )
        ),
        NOT(Fact(diagnosed=True)),
        salience=50
    )
    def glaucoma_partial(self):
        self.diagnosis_results.append({
            'disease': 'Possible Increased Eye Pressure (Glaucoma Risk)',
            'confidence': 'Medium (60-70%)',
            'severity': 'URGENT',
            'description': 'Symptoms may indicate increased eye pressure which requires immediate evaluation.',
            'causes': 'Potentially increased intraocular pressure',
            'treatment': [
                '🚨 Schedule urgent ophthalmologist appointment',
                'Do not delay - eye pressure can cause permanent damage',
                'Comprehensive eye pressure test needed',
                'Family history assessment important'
            ],
            'urgency': '🚨 URGENT - See ophthalmologist within 24-48 hours'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== DRY EYE SYNDROME ====================
    @Rule(
        Fact(action="diagnose"),
        OR(
            AND(
                EyeDisease(dryness=True),
                EyeDisease(burning_sensation=True)
            ),
            AND(
                EyeDisease(dryness=True),
                EyeDisease(gritty_feeling=True)
            ),
            AND(
                EyeDisease(watery_eyes=True),
                EyeDisease(eye_fatigue=True)
            )
        ),
        salience=100
    )
    def dry_eye_rule(self):
        self.diagnosis_results.append({
            'disease': 'Dry Eye Syndrome',
            'confidence': 'High (85-90%)',
            'severity': 'Mild to Moderate',
            'description': 'Condition where eyes don\'t produce enough tears or tears evaporate too quickly.',
            'causes': 'Aging, medications, environmental factors, screen time',
            'treatment': [
                'Use artificial tears/lubricating eye drops',
                'Take regular breaks from screens (20-20-20 rule)',
                'Use a humidifier in dry environments',
                'Omega-3 fatty acid supplements',
                'Avoid direct air flow (fans, AC) on eyes',
                'Blink more frequently'
            ],
            'urgency': '✅ Self-care possible, see doctor if persists over 2 weeks'
        })
        self.declare(Fact(diagnosed=True))
    
    # Partial match for Dry Eye
    @Rule(
        Fact(action="diagnose"),
        OR(
            EyeDisease(dryness=True),
            EyeDisease(burning_sensation=True),
            EyeDisease(gritty_feeling=True),
            EyeDisease(eye_fatigue=True)
        ),
        NOT(Fact(diagnosed=True)),
        salience=50
    )
    def dry_eye_partial(self):
        self.diagnosis_results.append({
            'disease': 'Possible Eye Irritation or Dry Eye',
            'confidence': 'Medium (60-70%)',
            'severity': 'Mild',
            'description': 'Symptoms suggest eye dryness or irritation, possibly from environmental factors.',
            'causes': 'Screen time, dry environments, insufficient blinking, aging',
            'treatment': [
                'Try over-the-counter artificial tears',
                'Take frequent breaks from screens',
                'Ensure adequate hydration',
                'Use a humidifier if in dry environment',
                'If symptoms persist beyond 1 week, see optometrist'
            ],
            'urgency': '✅ Self-care recommended, monitor symptoms'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== DIABETIC RETINOPATHY ====================
    @Rule(
        Fact(action="diagnose"),
        EyeDisease(has_diabetes=True),
        OR(
            EyeDisease(blurred_vision=True),
            EyeDisease(floaters=True),
            EyeDisease(vision_loss=True),
            EyeDisease(dark_spots=True)
        ),
        salience=100
    )
    def diabetic_retinopathy_rule(self):
        self.diagnosis_results.append({
            'disease': 'Diabetic Retinopathy',
            'confidence': 'High (80-90%)',
            'severity': 'Severe',
            'description': 'Diabetes complication that affects the blood vessels in the retina.',
            'causes': 'Prolonged high blood sugar damaging retinal blood vessels',
            'treatment': [
                '🚨 Requires immediate ophthalmologist consultation',
                'Strict blood sugar control',
                'Laser treatment (photocoagulation)',
                'Anti-VEGF injections',
                'Regular eye examinations (every 3-6 months)',
                'Possible surgical intervention if advanced'
            ],
            'urgency': '🚨 URGENT - Schedule ophthalmologist within 24-48 hours'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== MACULAR DEGENERATION ====================
    @Rule(
        Fact(action="diagnose"),
        EyeDisease(age=P(lambda x: x >= 50)),
        OR(
            AND(
                EyeDisease(blurred_vision=True),
                EyeDisease(central_vision_loss=True)
            ),
            AND(
                EyeDisease(distorted_vision=True),
                EyeDisease(difficulty_recognizing_faces=True)
            ),
            EyeDisease(dark_spots=True)
        ),
        salience=100
    )
    def macular_degeneration_rule(self):
        self.diagnosis_results.append({
            'disease': 'Age-Related Macular Degeneration (AMD)',
            'confidence': 'Medium-High (75-85%)',
            'severity': 'Moderate to Severe',
            'description': 'Progressive disease affecting the macula, the central part of the retina.',
            'causes': 'Aging, genetics, smoking, high blood pressure',
            'treatment': [
                'Anti-VEGF injections for wet AMD',
                'Vitamin supplements (AREDS formula)',
                'Eat leafy greens and fish rich in omega-3',
                'Quit smoking',
                'Regular monitoring with Amsler grid',
                'Low vision aids for advanced cases'
            ],
            'urgency': '⚠️ Schedule ophthalmologist appointment within 1 week'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== STYE ====================
    @Rule(
        Fact(action="diagnose"),
        EyeDisease(eyelid_swelling=True),
        OR(
            EyeDisease(painful_bump=True),
            AND(
                EyeDisease(redness=True),
                EyeDisease(tenderness=True)
            )
        ),
        salience=100
    )
    def stye_rule(self):
        self.diagnosis_results.append({
            'disease': 'Stye (Hordeolum)',
            'confidence': 'High (85-90%)',
            'severity': 'Mild',
            'description': 'Painful red bump on the eyelid caused by a blocked oil gland infection.',
            'causes': 'Bacterial infection of eyelid oil glands, poor hygiene',
            'treatment': [
                'Apply warm compress 3-4 times daily (10-15 minutes)',
                'Do NOT squeeze or pop the stye',
                'Keep area clean',
                'Avoid eye makeup until healed',
                'Use antibiotic ointment if prescribed',
                'Usually resolves in 7-10 days'
            ],
            'urgency': '✅ Self-care, see doctor if no improvement in 1 week'
        })
        self.declare(Fact(diagnosed=True))
    
    # Partial match for Stye
    @Rule(
        Fact(action="diagnose"),
        OR(
            EyeDisease(eyelid_swelling=True),
            EyeDisease(painful_bump=True)
        ),
        NOT(Fact(diagnosed=True)),
        salience=50
    )
    def stye_partial(self):
        self.diagnosis_results.append({
            'disease': 'Possible Eyelid Infection (Stye or Chalazion)',
            'confidence': 'Medium (65-75%)',
            'severity': 'Mild',
            'description': 'Eyelid swelling or bump may indicate a stye or chalazion.',
            'causes': 'Blocked oil gland, bacterial infection',
            'treatment': [
                'Apply warm compress several times daily',
                'Do NOT squeeze or pop any bumps',
                'Maintain good eyelid hygiene',
                'Avoid eye makeup temporarily',
                'See doctor if swelling increases or vision affected'
            ],
            'urgency': '✅ Self-care, monitor for 3-5 days'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== UVEITIS ====================
    @Rule(
        Fact(action="diagnose"),
        EyeDisease(eye_pain=True),
        EyeDisease(redness=True),
        OR(
            EyeDisease(light_sensitivity=True),
            EyeDisease(blurred_vision=True),
            EyeDisease(floaters=True)
        ),
        salience=100
    )
    def uveitis_rule(self):
        self.diagnosis_results.append({
            'disease': 'Uveitis',
            'confidence': 'Medium (70-75%)',
            'severity': 'Severe',
            'description': 'Inflammation of the uvea, the middle layer of the eye.',
            'causes': 'Autoimmune disorders, infections, injury, or unknown',
            'treatment': [
                '🚨 Requires immediate medical attention',
                'Corticosteroid eye drops',
                'Dilating eye drops to reduce pain',
                'Treat underlying condition if identified',
                'May require oral or injected steroids',
                'Can lead to permanent vision loss if untreated'
            ],
            'urgency': '🚨 URGENT - See ophthalmologist within 24 hours'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== GENERAL EYE PAIN ====================
    @Rule(
        Fact(action="diagnose"),
        EyeDisease(eye_pain=True),
        NOT(Fact(diagnosed=True)),
        salience=30
    )
    def eye_pain_general(self):
        self.diagnosis_results.append({
            'disease': 'Eye Pain - Multiple Possible Causes',
            'confidence': 'Low-Medium (50-60%)',
            'severity': 'Variable',
            'description': 'Eye pain can have many causes and requires professional evaluation.',
            'causes': 'Eye strain, infection, inflammation, foreign body, corneal abrasion, or other conditions',
            'treatment': [
                'Avoid rubbing the eye',
                'Rest your eyes from screens and bright lights',
                'Apply cool compress if helpful',
                'See eye doctor for proper diagnosis',
                'If severe pain, see doctor immediately'
            ],
            'urgency': '⚠️ See optometrist or ophthalmologist within 24-48 hours'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== GENERAL VISION PROBLEMS ====================
    @Rule(
        Fact(action="diagnose"),
        OR(
            EyeDisease(blurred_vision=True),
            EyeDisease(vision_loss=True)
        ),
        NOT(Fact(diagnosed=True)),
        salience=30
    )
    def vision_problems_general(self):
        self.diagnosis_results.append({
            'disease': 'Vision Changes - Requires Examination',
            'confidence': 'Low (40-50%)',
            'severity': 'Variable',
            'description': 'Vision changes can indicate various conditions from refractive errors to serious diseases.',
            'causes': 'Refractive error, cataracts, retinal issues, neurological problems, or other conditions',
            'treatment': [
                'Schedule comprehensive eye examination',
                'Document when vision changes occur',
                'Note any other symptoms',
                'Avoid driving if vision significantly impaired',
                'Urgent care needed if sudden vision loss'
            ],
            'urgency': '⚠️ Schedule eye examination within 1-2 weeks (sooner if worsening)'
        })
        self.declare(Fact(diagnosed=True))
    
    # ==================== NO CLEAR DIAGNOSIS - LAST RESORT ====================
    @Rule(
        Fact(action="diagnose"),
        NOT(Fact(diagnosed=True)),
        salience=1
    )
    def no_diagnosis_rule(self):
        self.diagnosis_results.append({
            'disease': 'Symptoms Require Professional Evaluation',
            'confidence': 'Unable to Determine',
            'severity': 'Unknown',
            'description': 'Your symptoms don\'t match a specific pattern. Professional examination is recommended.',
            'causes': 'Multiple possible causes - requires clinical examination',
            'treatment': [
                'Schedule comprehensive eye examination',
                'Keep detailed symptom diary (when, duration, severity)',
                'Note any triggers or patterns',
                'Bring list of current medications to appointment',
                'Consider if symptoms are related to recent activities or changes',
                'Don\'t ignore persistent symptoms'
            ],
            'urgency': '📋 Schedule eye examination with optometrist or ophthalmologist within 1-2 weeks'
        })
    
    def get_diagnosis(self):
        """Return all diagnosis results"""
        return self.diagnosis_results
    
    def reset_diagnosis(self):
        """Clear previous diagnosis"""
        self.diagnosis_results = []


# Symptom definitions for UI
SYMPTOMS = {
    'Visual Symptoms': [
        'blurred_vision',
        'vision_loss',
        'peripheral_vision_loss',
        'central_vision_loss',
        'distorted_vision',
        'night_vision_problems',
        'faded_colors',
        'halos_around_lights',
        'floaters',
        'dark_spots',
        'difficulty_recognizing_faces'
    ],
    'Eye Sensations': [
        'eye_pain',
        'dryness',
        'burning_sensation',
        'gritty_feeling',
        'itching',
        'tenderness',
        'light_sensitivity',
        'eye_fatigue'
    ],
    'Eye Appearance': [
        'redness',
        'watery_eyes',
        'discharge',
        'crusty_eyelids',
        'eyelid_swelling',
        'painful_bump'
    ],
    'Other Symptoms': [
        'headache'
    ]
}

SYMPTOM_LABELS = {
    'blurred_vision': 'Blurred Vision',
    'vision_loss': 'Vision Loss',
    'peripheral_vision_loss': 'Loss of Peripheral (Side) Vision',
    'central_vision_loss': 'Loss of Central Vision',
    'distorted_vision': 'Distorted Vision (straight lines appear wavy)',
    'night_vision_problems': 'Difficulty Seeing at Night',
    'faded_colors': 'Colors Appear Faded',
    'halos_around_lights': 'Halos Around Lights',
    'floaters': 'Floaters (spots in vision)',
    'dark_spots': 'Dark Spots in Vision',
    'difficulty_recognizing_faces': 'Difficulty Recognizing Faces',
    'eye_pain': 'Eye Pain',
    'dryness': 'Eye Dryness',
    'burning_sensation': 'Burning Sensation',
    'gritty_feeling': 'Gritty/Sandy Feeling',
    'itching': 'Itching',
    'tenderness': 'Tenderness',
    'light_sensitivity': 'Light Sensitivity',
    'eye_fatigue': 'Eye Fatigue',
    'redness': 'Red Eyes',
    'watery_eyes': 'Watery Eyes',
    'discharge': 'Eye Discharge',
    'crusty_eyelids': 'Crusty Eyelids (especially morning)',
    'eyelid_swelling': 'Eyelid Swelling',
    'painful_bump': 'Painful Bump on Eyelid',
    'headache': 'Headache'
}