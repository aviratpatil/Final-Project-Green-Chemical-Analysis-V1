from app.database import SessionLocal, engine
from app.models import Base, Ingredient

# Drop and create tables to ensure schema update
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    
    # SHAMPOO DATA (Existing)
    shampoo_ingredients = [
        # SOLVENTS & BASES
        {"name": "Water", "hazard_score": 0, "description": "Solvent.", "is_restricted": False},
        {"name": "Aqua", "hazard_score": 0, "description": "Water.", "is_restricted": False},
        {"name": "Glycerin", "hazard_score": 0, "description": "Moisturizer.", "is_restricted": False},
        {"name": "Aloe Barbadensis Leaf Juice", "hazard_score": 1, "description": "Soothing plant extract.", "is_restricted": False},
        
        # SURFACTANTS (CLEANSERS)
        {"name": "Sodium Lauryl Sulfate", "hazard_score": 4, "description": "Strong cleanser, skin irritant.", "is_restricted": False},
        {"name": "Sodium Laureth Sulfate", "hazard_score": 3, "description": "Cleanser, contamination concerns.", "is_restricted": False},
        {"name": "Cocamidopropyl Betaine", "hazard_score": 4, "description": "Mild cleanser, allergen.", "is_restricted": False},
        {"name": "Decyl Glucoside", "hazard_score": 1, "description": "Gentle plant-based cleanser.", "is_restricted": False},
        {"name": "Lauryl Glucoside", "hazard_score": 1, "description": "Gentle cleanser.", "is_restricted": False},
        {"name": "Coco-Glucoside", "hazard_score": 1, "description": "Gentle cleanser.", "is_restricted": False},
        {"name": "Sodium Cocoyl Isethionate", "hazard_score": 1, "description": "Mild cleanser from coconut.", "is_restricted": False},
        
        # CONDITIONING & SILICONES
        {"name": "Dimethicone", "hazard_score": 3, "description": "Silicone coat, traps impurities.", "is_restricted": False},
        {"name": "Amodimethicone", "hazard_score": 3, "description": "Silicone, builds up on hair.", "is_restricted": False},
        {"name": "Cyclopentasiloxane", "hazard_score": 5, "description": "Silicone, potential endocrine disruptor.", "is_restricted": False},
        {"name": "Panthenol", "hazard_score": 1, "description": "Vitamin B5, safe.", "is_restricted": False},
        {"name": "Guar Hydroxypropyltrimonium Chloride", "hazard_score": 1, "description": "Conditioning agent.", "is_restricted": False},
        {"name": "Polyquaternium-7", "hazard_score": 3, "description": "Anti-static, potential contamination.", "is_restricted": False},
        {"name": "Polyquaternium-10", "hazard_score": 1, "description": "Conditioning polymer.", "is_restricted": False},

        # PRESERVATIVES
        {"name": "Parabens", "hazard_score": 8, "description": "Endocrine disruptor.", "is_restricted": True},
        {"name": "Methylparaben", "hazard_score": 7, "description": "Preservative, hormonal link.", "is_restricted": True},
        {"name": "Propylparaben", "hazard_score": 9, "description": "Strong endocrine disruptor.", "is_restricted": True},
        {"name": "Phenoxyethanol", "hazard_score": 4, "description": "Preservative, skin irritant.", "is_restricted": False},
        {"name": "Sodium Benzoate", "hazard_score": 3, "description": "Preservative, safe in low dose.", "is_restricted": False},
        {"name": "Methylisothiazolinone", "hazard_score": 7, "description": "Strong allergen.", "is_restricted": True},
        {"name": "Methylchloroisothiazolinone", "hazard_score": 7, "description": "Strong allergen.", "is_restricted": True},
        {"name": "Benzyl Alcohol", "hazard_score": 5, "description": "Preservative and fragrance allergen.", "is_restricted": False},
        {"name": "DMDM Hydantoin", "hazard_score": 7, "description": "Formaldehyde releaser.", "is_restricted": True},

        # FRAGRANCE & OILS
        {"name": "Fragrance", "hazard_score": 8, "description": "Undisclosed chemicals, allergens.", "is_restricted": False},
        {"name": "Parfum", "hazard_score": 8, "description": "Synonym for Fragrance.", "is_restricted": False},
        {"name": "Limonene", "hazard_score": 6, "description": "Citrus scent, allergen.", "is_restricted": False},
        {"name": "Linalool", "hazard_score": 5, "description": "Floral scent, allergen.", "is_restricted": False},
        {"name": "Citronellol", "hazard_score": 5, "description": "Rose scent, allergen.", "is_restricted": False},
        {"name": "Argania Spinosa Kernel Oil", "hazard_score": 0, "description": "Argan oil, enriching.", "is_restricted": False},
        {"name": "Cocos Nucifera Oil", "hazard_score": 0, "description": "Coconut oil.", "is_restricted": False},
        {"name": "Butyrospermum Parkii Butter", "hazard_score": 0, "description": "Shea butter.", "is_restricted": False},

        # OTHERS
        {"name": "Citric Acid", "hazard_score": 2, "description": "pH adjuster.", "is_restricted": False},
        {"name": "Sodium Chloride", "hazard_score": 0, "description": "Salt, thickener.", "is_restricted": False},
        {"name": "Sodium Hydroxide", "hazard_score": 3, "description": "pH adjuster, irritant neat.", "is_restricted": False},
        {"name": "Tetrasodium EDTA", "hazard_score": 2, "description": "Chelating agent.", "is_restricted": False},
        {"name": "Disodium EDTA", "hazard_score": 2, "description": "Chelating agent.", "is_restricted": False},
        {"name": "Cocamide MEA", "hazard_score": 5, "description": "Foaming agent, contamination risk.", "is_restricted": False},
        {"name": "Cocamide DEA", "hazard_score": 7, "description": "Carcinogen suspect. California Prop 65 listed.", "is_restricted": True},
        {"name": "Propylene Glycol", "hazard_score": 3, "description": "Penetration enhancer.", "is_restricted": False},
        {"name": "Alcohol Denat", "hazard_score": 4, "description": "Drying alcohol.", "is_restricted": False},
        {"name": "Cetyl Alcohol", "hazard_score": 1, "description": "Fatty alcohol, good.", "is_restricted": False},
        {"name": "Stearyl Alcohol", "hazard_score": 1, "description": "Fatty alcohol, good.", "is_restricted": False},
        
        # MISSING ITEMS FROM SCREENSHOT
        {"name": "TEA-Dodecylbenzenesulfonate", "hazard_score": 3, "description": "Surfactant/Cleanser. Safe in rinse-off products.", "is_restricted": False},
        {"name": "Dodecylbenzenesulfonate", "hazard_score": 3, "description": "Surfactant/Cleanser.", "is_restricted": False},
        {"name": "TEA-Sulfate", "hazard_score": 4, "description": "Surfactant. Potential sensitizer.", "is_restricted": False},
        {"name": "Sodium Salicylate", "hazard_score": 3, "description": "Preservative/Anti-dandruff.", "is_restricted": False},
        {"name": "Laureth-7", "hazard_score": 3, "description": "Emulsifier. Contamination concern (1,4-dioxane).", "is_restricted": False},
        {"name": "PPG-9", "hazard_score": 3, "description": "Emollient/Solvent.", "is_restricted": False},
        {"name": "Carbomer", "hazard_score": 1, "description": "Thickener. Safe.", "is_restricted": False},
        {"name": "Mica", "hazard_score": 2, "description": "Mineral pigment.", "is_restricted": False},
        {"name": "Titanium Dioxide", "hazard_score": 3, "description": "Pigment/Sunscreen. Safe on skin.", "is_restricted": False},
        {"name": "CI 77891", "hazard_score": 3, "description": "Titanium Dioxide (Pigment).", "is_restricted": False},
        {"name": "Lysine HCl", "hazard_score": 0, "description": "Amino acid. Hair conditioning.", "is_restricted": False},
        {"name": "Zinc Gluconate", "hazard_score": 0, "description": "Skin conditioning.", "is_restricted": False},
        {"name": "Hydroxypropyl Methylcellulose", "hazard_score": 0, "description": "Thickener/Stabilizer.", "is_restricted": False},
        {"name": "Ehtylhexyl Methoxycinnamate", "hazard_score": 5, "description": "UV Filter. Endocrine disruption concern.", "is_restricted": False},
        {"name": "BHT", "hazard_score": 6, "description": "Antioxidant. Lung/Skin irritant.", "is_restricted": True},
        {"name": "Butylated Hydroxytoluene", "hazard_score": 6, "description": "Antioxidant (BHT).", "is_restricted": True},
        # SPECIFIC FRAGRANCE ALLERGENS & BANNED ITEMS
        {"name": "Benzyl Benzoate", "hazard_score": 5, "description": "Fragrance ingredient/Solvent. Known allergen.", "is_restricted": True},
        {"name": "Butylphenyl Methylpropional", "hazard_score": 10, "description": "Lilial. Reprotoxic. BANNED in EU & UK.", "is_restricted": True},
        {"name": "Coumarin", "hazard_score": 7, "description": "Fragrance. Strong allergen. Restricted concentration.", "is_restricted": True},
        {"name": "Hexyl Cinnamal", "hazard_score": 5, "description": "Fragrance. Known allergen.", "is_restricted": True},
        {"name": "Linalool", "hazard_score": 5, "description": "Fragrance. Common allergen (Lavender).", "is_restricted": True},
        {"name": "Amyl Cinnamal", "hazard_score": 5, "description": "Fragrance. Known allergen.", "is_restricted": True},
        {"name": "Citral", "hazard_score": 5, "description": "Fragrance. Known allergen (Citrus).", "is_restricted": True},
        {"name": "Eugenol", "hazard_score": 5, "description": "Fragrance. Known allergen (Clove).", "is_restricted": True},
        {"name": "Geraniol", "hazard_score": 5, "description": "Fragrance. Known allergen (Rose).", "is_restricted": True},
        {"name": "Benzyl Salicylate", "hazard_score": 5, "description": "Fragrance/UV absorber. Allergen.", "is_restricted": True},
        {"name": "Limonene", "hazard_score": 5, "description": "Fragrance (Citrus). Allergen.", "is_restricted": True},

        # HERBAL & ACTIVE INGREDIENTS
        {"name": "Amla", "hazard_score": 0, "description": "Indian Gooseberry. Hair tonic.", "is_restricted": False},
        {"name": "Emblica officinalis", "hazard_score": 0, "description": "Amla.", "is_restricted": False},
        {"name": "Hibiscus rosa-sinensis", "hazard_score": 0, "description": "Hibiscus. Hair growth promoter.", "is_restricted": False},
        {"name": "Reetha", "hazard_score": 0, "description": "Soapnut. Natural cleanser.", "is_restricted": False},
        {"name": "Sapindus trifoliatus", "hazard_score": 0, "description": "Reetha.", "is_restricted": False},
        {"name": "Methi", "hazard_score": 0, "description": "Fenugreek. Conditioning.", "is_restricted": False},
        {"name": "Trigonella foenum-graeceum", "hazard_score": 0, "description": "Fenugreek.", "is_restricted": False},
        {"name": "Henna", "hazard_score": 1, "description": "Natural dye/Conditioner. Safe.", "is_restricted": False},
        {"name": "Lawsonia inermis", "hazard_score": 1, "description": "Henna.", "is_restricted": False},
        {"name": "Badam", "hazard_score": 0, "description": "Almond.", "is_restricted": False},
        {"name": "Prunus amygdalus", "hazard_score": 0, "description": "Sweet Almond.", "is_restricted": False},
        {"name": "Mulethi", "hazard_score": 0, "description": "Licorice root. Soothing.", "is_restricted": False},
        {"name": "Glycyrrhiza glabra", "hazard_score": 0, "description": "Licorice.", "is_restricted": False},
        {"name": "Bhringraj", "hazard_score": 0, "description": "Hair growth herb.", "is_restricted": False},
        {"name": "Eclipta alba", "hazard_score": 0, "description": "Bhringraj.", "is_restricted": False},
        {"name": "Kumari", "hazard_score": 0, "description": "Aloe Vera.", "is_restricted": False},
        {"name": "Aloe barbadensis", "hazard_score": 0, "description": "Aloe Vera.", "is_restricted": False},
        {"name": "Rosemary Oil", "hazard_score": 1, "description": "Essential oil. Stimulates scalp.", "is_restricted": False},
        {"name": "Tea Tree Oil", "hazard_score": 2, "description": "Antimicrobial. Can irritate sensitive skin.", "is_restricted": False},
        {"name": "Menthol", "hazard_score": 2, "description": "Cooling agent. Irritant for eyes.", "is_restricted": False},
        {"name": "Salicylic Acid", "hazard_score": 4, "description": "Exfoliant/Preservative. Restricted in children's products.", "is_restricted": True},
        {"name": "Lactic Acid", "hazard_score": 2, "description": "AHA Exfoliant.", "is_restricted": False},
        {"name": "Zinc Pyrithione", "hazard_score": 6, "description": "Anti-dandruff. Restricted.", "is_restricted": True},
        {"name": "Climbazole", "hazard_score": 4, "description": "Anti-fungal preservative.", "is_restricted": False},

        # FUNCTIONAL CHEMICALS & EXCIPIENTS
        {"name": "Glycol Distearate", "hazard_score": 1, "description": "Pearlizing agent.", "is_restricted": False},
        {"name": "Sodium Citrate", "hazard_score": 0, "description": "pH buffer.", "is_restricted": False},
        {"name": "Sodium Xylenesulfonate", "hazard_score": 1, "description": "Surfactant/Thickener.", "is_restricted": False},
        {"name": "Guar Hydroxypropyltrimonium Chloride", "hazard_score": 1, "description": "Conditioning agent.", "is_restricted": False},
        {"name": "Polydimethylsiloxane", "hazard_score": 3, "description": "Dimethicone (Silicone).", "is_restricted": False},
        {"name": "Laureth-4", "hazard_score": 3, "description": "Emulsifier. Contamination risk.", "is_restricted": False},
        {"name": "Cocodimonium Hydroxypropyl Hydrolyzed Wheat Protein", "hazard_score": 0, "description": "Conditioning protein.", "is_restricted": False},
        {"name": "Dimethiconol", "hazard_score": 3, "description": "Silicone gum.", "is_restricted": False},
        {"name": "Sodium Lauroyl Isethionate", "hazard_score": 1, "description": "Mild surfactant.", "is_restricted": False},
        {"name": "Stearic Acid", "hazard_score": 0, "description": "Fatty acid/Thickener.", "is_restricted": False},
        {"name": "Sodium Palmitate", "hazard_score": 0, "description": "Cleansing agent (Soap).", "is_restricted": False},
        {"name": "Mineral Oil", "hazard_score": 1, "description": "Occlusive moisturizer.", "is_restricted": False},
        {"name": "Shea Oil", "hazard_score": 0, "description": "Moisturizer.", "is_restricted": False},
        {"name": "PPG-5-Ceteth-20", "hazard_score": 3, "description": "Emulsifier. Contamination risk.", "is_restricted": False},
        {"name": "2-Oleamido-1,3-Octadecanediol", "hazard_score": 0, "description": "Ceramide. Identical to skin lipids.", "is_restricted": False},

        # COLORS
        {"name": "CI 19140", "hazard_score": 3, "description": "Yellow 5. Artificial color.", "is_restricted": False},
        {"name": "CI 16035", "hazard_score": 3, "description": "Red 40. Artificial color.", "is_restricted": False},
        {"name": "Quinoline Yellow WS", "hazard_score": 4, "description": "Synthetic yellow dye.", "is_restricted": True},
        {"name": "Quinazarine Green SS", "hazard_score": 5, "description": "Synthetic dye.", "is_restricted": True},
        {"name": "Titanium Dioxide", "hazard_score": 2, "description": "Whitening pigment.", "is_restricted": False},
    ]

    toothpaste_ingredients = [
        # COMMON TOOTHPASTE INGREDIENTS
        {"name": "Sodium Fluoride", "hazard_score": 2, "description": "Cavity protection. Toxic if swallowed in large amounts.", "is_restricted": False},
        {"name": "Stannous Fluoride", "hazard_score": 2, "description": "Cavity/Gingivitis protection. Can stain teeth.", "is_restricted": False},
        {"name": "Sodium Monofluorophosphate", "hazard_score": 2, "description": "Cavity protection (Fluoride source).", "is_restricted": False},
        {"name": "Triclosan", "hazard_score": 7, "description": "Antibacterial. Endocrine disruptor concern. Banned in some soaps.", "is_restricted": True},
        {"name": "Hydrated Silica", "hazard_score": 1, "description": "Abrasive/Whitening. Generally safe.", "is_restricted": False},
        {"name": "Sorbitol", "hazard_score": 0, "description": "Sweetener/Humectant. Safe.", "is_restricted": False},
        {"name": "Xylitol", "hazard_score": 0, "description": "Sweetener. Prevents cavities. Safe.", "is_restricted": False},
        {"name": "Sodium Saccharin", "hazard_score": 3, "description": "Artificial sweetener. Some cancer concerns in past (debunked but controversial).", "is_restricted": False},
        {"name": "Calcium Carbonate", "hazard_score": 0, "description": "Abrasive. Safe.", "is_restricted": False},
        {"name": "Carrageenan", "hazard_score": 3, "description": "Thickener. Potential inflammation.", "is_restricted": False},
        {"name": "Cellulose Gum", "hazard_score": 0, "description": "Thickener. Safe.", "is_restricted": False},
        {"name": "Xanthan Gum", "hazard_score": 0, "description": "Thickener. Safe.", "is_restricted": False},
        {"name": "Sodium Lauryl Sulfate", "hazard_score": 4, "description": "Foaming agent. Can cause canker sores.", "is_restricted": False},
        {"name": "Titanium Dioxide", "hazard_score": 3, "description": "Whitening pigment.", "is_restricted": False},
        {"name": "PEG-6", "hazard_score": 3, "description": "Humectant. Contamination concern.", "is_restricted": False},
        {"name": "PEG-8", "hazard_score": 3, "description": "Humectant. Contamination concern.", "is_restricted": False},
        {"name": "PEG-32", "hazard_score": 3, "description": "Humectant/Solvent. Contamination concern.", "is_restricted": False},
        {"name": "Propylene Glycol", "hazard_score": 3, "description": "Humectant.", "is_restricted": False},
        {"name": "Cocamidopropyl Betaine", "hazard_score": 4, "description": "Foaming agent. Allergen.", "is_restricted": False},
        {"name": "Zinc Citrate", "hazard_score": 1, "description": "Tartar control.", "is_restricted": False},
        {"name": "Zinc Sulfate", "hazard_score": 2, "description": "Antimicrobial.", "is_restricted": False},
        {"name": "Potassium Nitrate", "hazard_score": 1, "description": "Sensitivity relief.", "is_restricted": False},
        {"name": "Sodium Hydroxide", "hazard_score": 3, "description": "pH adjuster. Irritant.", "is_restricted": False},
        {"name": "Sodium Bicarbonate", "hazard_score": 0, "description": "Baking Soda. Whitening.", "is_restricted": False},
        {"name": "Magnesium Aluminium Silicate", "hazard_score": 1, "description": "Thickener/Abrasive.", "is_restricted": False},
        {"name": "Sodium Silicate", "hazard_score": 3, "description": "pH adjuster/Buffer.", "is_restricted": False},

        # FLAVORS & COLORS
        {"name": "Flavor", "hazard_score": 4, "description": "Artificial flavor. Undisclosed chemicals.", "is_restricted": False},
        {"name": "Aroma", "hazard_score": 4, "description": "Flavor/Scent.", "is_restricted": False},
        {"name": "Blue 1", "hazard_score": 3, "description": "Artificial Color (CI 42090).", "is_restricted": False},
        {"name": "CI 42090", "hazard_score": 3, "description": "Blue 1.", "is_restricted": False},
        {"name": "CI 74160", "hazard_score": 3, "description": "Blue Pigment.", "is_restricted": False},
        {"name": "CI 12490", "hazard_score": 4, "description": "Red Pigment.", "is_restricted": False},
        {"name": "CI 16035", "hazard_score": 3, "description": "Red 40.", "is_restricted": False},
        {"name": "CI 16255", "hazard_score": 3, "description": "Acid Red 18.", "is_restricted": False},
        {"name": "CI 17200", "hazard_score": 3, "description": "Red 33.", "is_restricted": False},
        {"name": "CI 77891", "hazard_score": 3, "description": "Titanium Dioxide (White).", "is_restricted": False},
        {"name": "Synthetic Fluorphlogopite", "hazard_score": 1, "description": "Glitter agent.", "is_restricted": False},

        # PRESERVATIVES & ADDITIVES
        {"name": "Sodium Benzoate", "hazard_score": 3, "description": "Preservative.", "is_restricted": False},
        {"name": "Benzyl Alcohol", "hazard_score": 5, "description": "Preservative. Allergen.", "is_restricted": False},
        {"name": "Methylparaben", "hazard_score": 7, "description": "Preservative. Endocrine disruptor.", "is_restricted": True},
        {"name": "Propylparaben", "hazard_score": 7, "description": "Preservative. Endocrine disruptor.", "is_restricted": True},

        # HERBAL & NATURAL EXTRACTS
        {"name": "Clove", "hazard_score": 0, "description": "Natural antiseptic/analgesic.", "is_restricted": False},
        {"name": "Eugenia Caryophyllus Leaf Oil", "hazard_score": 2, "description": "Clove Oil. Potent.", "is_restricted": False},
        {"name": "Eugenol", "hazard_score": 5, "description": "Component of Clove Oil. Allergen.", "is_restricted": True},
        {"name": "Tomar", "hazard_score": 0, "description": "Toothache tree seeds. Analgesic.", "is_restricted": False},
        {"name": "Zanthoxylum armatum", "hazard_score": 0, "description": "Tomar.", "is_restricted": False},
        {"name": "Neem", "hazard_score": 0, "description": "Antibacterial.", "is_restricted": False},
        {"name": "Azadirachta indica", "hazard_score": 0, "description": "Neem.", "is_restricted": False},
        {"name": "Melia Azadirachta Leaf Extract", "hazard_score": 0, "description": "Neem Extract.", "is_restricted": False},
        {"name": "Pudina", "hazard_score": 0, "description": "Mint. Fresh breath.", "is_restricted": False},
        {"name": "Menthol", "hazard_score": 1, "description": "Cooling agent.", "is_restricted": False},
        {"name": "Tulsi", "hazard_score": 0, "description": "Holy Basil.", "is_restricted": False},
        {"name": "Ocimum sanctum", "hazard_score": 0, "description": "Tulsi.", "is_restricted": False},
        {"name": "Babool", "hazard_score": 0, "description": "Acacia arabica. Astringent for gums.", "is_restricted": False},
        {"name": "Acacia Arabica", "hazard_score": 0, "description": "Babool.", "is_restricted": False},
        {"name": "Meswak", "hazard_score": 0, "description": "Salvadora persica. Natural toothbrush.", "is_restricted": False},
        {"name": "Salvadora persica", "hazard_score": 0, "description": "Meswak.", "is_restricted": False},
        {"name": "Vajradanti", "hazard_score": 0, "description": "Barleria prionitis. Gum strengthener.", "is_restricted": False},
        {"name": "Triphala", "hazard_score": 0, "description": "Ayurvedic blend.", "is_restricted": False},
        {"name": "Mulethi", "hazard_score": 0, "description": "Licorice.", "is_restricted": False},
        {"name": "Glycyrrhiza glabra", "hazard_score": 0, "description": "Mulethi.", "is_restricted": False},
        {"name": "Akarkara", "hazard_score": 0, "description": "Anacyclus pyrethrum. Root for toothache.", "is_restricted": False},
        {"name": "Khadir", "hazard_score": 0, "description": "Acacia catechu. Astringent.", "is_restricted": False},
        {"name": "Bakul", "hazard_score": 0, "description": "Mimusops elengi. Strengthens teeth.", "is_restricted": False},
        {"name": "Vidanga", "hazard_score": 0, "description": "Embelia ribes. Antibacterial.", "is_restricted": False},
        {"name": "Pippali", "hazard_score": 0, "description": "Long pepper.", "is_restricted": False},
        {"name": "Sunthi", "hazard_score": 0, "description": "Ginger.", "is_restricted": False},
        {"name": "Zingiber officinale", "hazard_score": 0, "description": "Ginger.", "is_restricted": False},
        {"name": "Maricha", "hazard_score": 0, "description": "Black Pepper.", "is_restricted": False},
        {"name": "Piper nigrum", "hazard_score": 0, "description": "Black Pepper.", "is_restricted": False},
        {"name": "Kapoor", "hazard_score": 1, "description": "Camphor. Cooling.", "is_restricted": False},
        {"name": "Cinnamomum camphora", "hazard_score": 1, "description": "Camphor.", "is_restricted": False},
        {"name": "Lavanga", "hazard_score": 0, "description": "Clove.", "is_restricted": False},
        {"name": "Pomegranate", "hazard_score": 0, "description": "Fruit extract. Astrigent.", "is_restricted": False},
        {"name": "Punica Granatum", "hazard_score": 0, "description": "Pomegranate.", "is_restricted": False},
        {"name": "Sphatika Bhasma", "hazard_score": 1, "description": "Alum. Astringent.", "is_restricted": False},
        {"name": "Stevia Rebaudiana Extract", "hazard_score": 0, "description": "Natural sweetener.", "is_restricted": False},
        {"name": "Thymol", "hazard_score": 2, "description": "Thyme oil component. Antiseptic.", "is_restricted": False},
        {"name": "Bromelain", "hazard_score": 0, "description": "Pineapple enzyme. Whitening.", "is_restricted": False},
        {"name": "Limonene", "hazard_score": 5, "description": "Citrus oil component. Allergen.", "is_restricted": True},

        # BATCH 2 - ADDITIONAL INGREDIENTS
        {"name": "Sodium Hexametaphosphate", "hazard_score": 1, "description": "Tartar control/Anti-stain agent.", "is_restricted": False},
        {"name": "Zinc Lactate", "hazard_score": 1, "description": "Breath freshener/Tartar control.", "is_restricted": False},
        {"name": "Sodium Gluconate", "hazard_score": 0, "description": "Chelating agent.", "is_restricted": False},
        {"name": "Chondrus Crispus Powder", "hazard_score": 0, "description": "Carrageenan (Seaweed). Thickener.", "is_restricted": False},
        {"name": "Trisodium Phosphate", "hazard_score": 3, "description": "pH adjuster/Buffer. Strong alkaline.", "is_restricted": False},
        {"name": "Stannous Chloride", "hazard_score": 3, "description": "Stabilizer for Stannous Fluoride.", "is_restricted": False},
        {"name": "Steviol Glycosides", "hazard_score": 0, "description": "Stevia. Natural sweetener.", "is_restricted": False},
        {"name": "CI 77491", "hazard_score": 2, "description": "Iron Oxides (Red Pigment).", "is_restricted": False},
        {"name": "Sodium Carboxymethyl Cellulose", "hazard_score": 0, "description": "CMC/Cellulose Gum. Thickener.", "is_restricted": False},
        {"name": "Sodium Methylparaben", "hazard_score": 7, "description": "Preservative. Endocrine disruptor.", "is_restricted": True},
        {"name": "Sodium Propylparaben", "hazard_score": 7, "description": "Preservative. Endocrine disruptor.", "is_restricted": True},
        {"name": "Brilliant Blue FCF", "hazard_score": 3, "description": "Blue 1 (Artificial Color).", "is_restricted": False},
    ]

    # SEED SHAMPOO
    for item in shampoo_ingredients:
        # Check if exists in shampoo category
        exists = db.query(Ingredient).filter(
            Ingredient.name == item["name"],
            Ingredient.category == "shampoo"
        ).first()
        
        if not exists:
            new_item = Ingredient(
                name=item["name"],
                hazard_score=item["hazard_score"],
                description=item["description"],
                concerns=item.get("description", ""),
                is_restricted=item["is_restricted"],
                common_names=item["name"].lower(),
                category="shampoo"
            )
            db.add(new_item)
            print(f"Added Shampoo: {item['name']}")

    # SEED TOOTHPASTE
    for item in toothpaste_ingredients:
        # Check if exists in toothpaste category
        exists = db.query(Ingredient).filter(
            Ingredient.name == item["name"],
            Ingredient.category == "toothpaste"
        ).first()
        
        if not exists:
            new_item = Ingredient(
                name=item["name"],
                hazard_score=item["hazard_score"],
                description=item["description"],
                concerns=item.get("description", ""),
                is_restricted=item["is_restricted"],
                common_names=item["name"].lower(),
                category="toothpaste"
            )
            db.add(new_item)
            print(f"Added Toothpaste: {item['name']}")

    db.commit()
    db.close()

if __name__ == "__main__":
    seed_data()
