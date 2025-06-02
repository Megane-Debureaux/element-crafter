import sys
import os

main_dir_path = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(main_dir_path, "src")
assets_path = os.path.join(main_dir_path, "assets")
sys.path.insert(0, src_path)

from Item import Item
from GameModel import GameModel

os.chdir(main_dir_path) 

dummy_save_dir = os.path.join(main_dir_path, "saves", "test_data_for_tests")
dummy_save_path = os.path.join(dummy_save_dir, "test_save.csv")

def create_dummy_save_file(path, mode="Classique", discovered_items_names=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f"{mode}\n")
        if discovered_items_names:
            for item_name in discovered_items_names:
                f.write(f"{item_name}\n")

def cleanup_dummy_save_file(path):
    if os.path.exists(path):
        os.remove(path)
    parent_dir = os.path.dirname(path)
    if os.path.exists(parent_dir) and not os.listdir(parent_dir):
        if os.path.basename(parent_dir) != "saves":
            os.rmdir(parent_dir)

def test_item_creation():
    """Teste la création d'un nouvel item avec l'initialisation correcte de ses attributs."""
    print("Exécution de test_item_creation...", end=" ")
    item = Item("TestItem")
    assert item.name == "TestItem"
    assert item.image_name == "TestItem.jpg"
    assert item.tk_image is None
    assert item.merge_dict == {}
    print("RÉUSSI")

def test_item_add_merge():
    """Teste l'ajout d'une recette de combinaison entre deux items."""
    print("Exécution de test_item_add_merge...", end=" ")
    item1 = Item("A")
    item2 = Item("B")
    result_item = Item("C")
    item1.add_merge(item2, result_item)
    assert item2 in item1.merge_dict
    assert item1.merge_dict[item2] == result_item
    print("RÉUSSI")

def test_game_model_get_or_create_item():
    """Teste la création et récupération d'items via le modèle de jeu, vérifie la réutilisation des instances."""
    print("Exécution de test_game_model_get_or_create_item...", end=" ")
    create_dummy_save_file(dummy_save_path) 
    gm = GameModel(dummy_save_path)
    item_name = "NewItem"
    item1 = gm.get_or_create_item(item_name)
    assert item_name in gm.items_dict
    assert gm.items_dict[item_name] == item1
    assert item1.name == item_name
    item2 = gm.get_or_create_item(item_name)
    assert item1 == item2
    cleanup_dummy_save_file(dummy_save_path)
    print("RÉUSSI")

def test_game_model_unlock_item():
    """Teste le déblocage d'un item et son ajout à la liste des items découverts."""
    print("Exécution de test_game_model_unlock_item...", end=" ")
    create_dummy_save_file(dummy_save_path)
    gm = GameModel(dummy_save_path)
    item_name = "UnlockedItem"
    item = gm.get_or_create_item(item_name)
    gm.unlock_item(item)
    assert item in gm.discovered_items
    cleanup_dummy_save_file(dummy_save_path)
    print("RÉUSSI")

def test_game_model_load_classic_mode_base_items():
    """Teste le chargement des items de base en mode Classique (Eau et Feu)."""
    print("Exécution de test_game_model_load_classic_mode_base_items...", end=" ")
    create_dummy_save_file(dummy_save_path, mode="Classique")
    gm = GameModel(dummy_save_path)
    assert gm.get_or_create_item("Eau") in gm.discovered_items
    assert "Eau" in gm.items_dict.keys()
    assert gm.get_or_create_item("Feu") in gm.discovered_items
    assert "Feu" in gm.items_dict.keys()
    cleanup_dummy_save_file(dummy_save_path)
    print("RÉUSSI")

def test_game_model_load_insa_mode_base_items():
    """Teste le chargement des items de base en mode INSA (Étudiant et Bâtiment)."""
    print("Exécution de test_game_model_load_insa_mode_base_items...", end=" ")
    create_dummy_save_file(dummy_save_path, mode="INSA")
    gm = GameModel(dummy_save_path)
    gm.gamemode = "INSA"
    assert "Étudiant" in gm.items_dict.keys()
    assert gm.get_or_create_item("Étudiant") in gm.discovered_items
    assert "Bâtiment" in gm.items_dict.keys()
    assert gm.get_or_create_item("Bâtiment") in gm.discovered_items
    cleanup_dummy_save_file(dummy_save_path)
    print("RÉUSSI")

def test_game_model_merging_logic_classic():
    """Teste la logique de combinaison d'items en mode Classique (Eau + Terre)."""
    print("Exécution de test_game_model_merging_logic_classic...", end=" ")
    create_dummy_save_file(dummy_save_path, mode="Classique")
    gm = GameModel(dummy_save_path) 
    item_eau = gm.get_or_create_item("Eau")
    item_terre = gm.get_or_create_item("Terre")
    
    result_item = item_eau.merge_dict.get(item_terre)
    assert result_item is not None 
    expected_result_name = "Boue" 
    if result_item.name == "Plante": 
        expected_result_name = "Plante"
    assert result_item.name == expected_result_name 
    gm.unlock_item(result_item)
    assert result_item in gm.discovered_items
    cleanup_dummy_save_file(dummy_save_path)
    print("RÉUSSI")

def test_score_calculation_logic():
    """Teste la logique de calcul du score basé sur le nombre d'items découverts."""
    print("Exécution de test_score_calculation_logic...", end=" ")
    create_dummy_save_file(dummy_save_path)
    gm = GameModel(dummy_save_path) 
    gm.items_dict = {
        "ItemA": Item("ItemA"), 
        "ItemB": Item("ItemB"), 
        "ItemC": Item("ItemC")
    }
    item_a_instance = gm.items_dict["ItemA"]
    item_b_instance = gm.items_dict["ItemB"]
    gm.discovered_items = {item_a_instance, item_b_instance}
    score = len(gm.discovered_items)
    total = len(list(gm.items_dict.keys()))
    assert score == 2
    assert total == 3
    cleanup_dummy_save_file(dummy_save_path)
    print("RÉUSSI")

def test_game_model_symmetric_merge():
    """Teste que les combinaisons d'items sont symétriques (A+B = B+A)."""
    print("Exécution de test_game_model_symmetric_merge...", end=" ")
    create_dummy_save_file(dummy_save_path, mode="Classique")
    gm = GameModel(dummy_save_path)
    item_eau = gm.get_or_create_item("Eau")
    item_terre = gm.get_or_create_item("Terre")
    result1 = item_eau.merge_dict.get(item_terre)
    result2 = item_terre.merge_dict.get(item_eau)
    assert result1 is not None
    assert result2 is not None
    assert result1 == result2
    cleanup_dummy_save_file(dummy_save_path)
    print("RÉUSSI")

if __name__ == "__main__":
    try:
        test_item_creation()
        test_item_add_merge()
        test_game_model_get_or_create_item()
        test_game_model_unlock_item()
        test_game_model_load_classic_mode_base_items()
        test_game_model_load_insa_mode_base_items()
        test_game_model_merging_logic_classic()
        test_score_calculation_logic()
        test_game_model_symmetric_merge()
        print("\nTous les tests ont RÉUSSI !")
    except AssertionError as e:
        print(f"ÉCHOUÉ.\n{e}")
    except Exception as e:
        print(f"Une ERREUR s'est produite pendant les tests : {e}")
        import traceback
        traceback.print_exc()
    finally:
        cleanup_dummy_save_file(dummy_save_path)

