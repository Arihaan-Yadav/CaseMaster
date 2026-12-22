import argparse
import os
import time
from getpass import getpass

from auth.authentication import Auth
from exceptions.exceptions import (
    CaseFileNotFoundError,
    CorruptedOrInvalidFileError,
    DuplicateClueError,
    DuplicateNoteError,
    DuplicateWitnessError,
    InvalidClueError,
    InvalidPasswordError,
    NoPasswordSetError,
    PasswordAlreadySetError,
    PasswordTooShortError,
    WitnessNotFoundError,
)
from models.cases import Case
from models.clues import Clue
from models.notes import Note
from models.witnesses import Witness
from storage.json_storage import load_case, save_case


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="CaseFile - Investigation Management System"
    )

    auth_group = parser.add_mutually_exclusive_group()

    auth_group.add_argument(
        "-l",
        "--login",
        action="store_true",
        help="Log into CaseFile",
    )

    auth_group.add_argument(
        "--set-password",
        action="store_true",
        help="Set the CaseFile password",
    )

    auth_group.add_argument(
        "--change-password",
        action="store_true",
        help="Change the CaseFile password",
    )

    auth_group.add_argument(
        "--remove-password",
        action="store_true",
        help="Remove the CaseFile password",
    )

    return parser.parse_args()


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")


def cli():
    cases = {}

    clear_screen()
    print("=" * 50)
    print("              🔎 CASEFILE 🔎")
    print("=" * 50)
    print()
    print("Welcome to CaseFile!")
    print("Your investigation management system.")
    time.sleep(2)

    while True:
        clear_screen()
        print("1.  Create Case")
        print("2.  View Case")
        print("3.  List Cases")
        print("4.  Search Cases")
        print("5.  Close Case")
        print("6.  Reopen Case")
        print()
        print("7.  Add Clue")
        print("8.  View Clue")
        print("9.  Verify Clue")
        print("10. Unverify Clue")
        print()
        print("11. Add Witness")
        print("12. View Witness")
        print("13. Update Witness Statement")
        print("14. Link Clue to Witness")
        print("15. Unlink Clue from Witness")
        print()
        print("16. Add Note")
        print("17. View Note")
        print("18. Update Note")
        print("19. Delete Note")
        print()
        print("20. View Case Statistics")
        print()
        print("21. Save Case")
        print("22. Load Case")
        print()
        print("23. Exit")
        print("=" * 50)

        choice = input("Enter your choice: ").strip()
        print()

        # ---------------- CREATE CASE ----------------
        if choice == "1":
            print("=" * 50)
            print("                CREATE CASE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID. Please enter a number.")
                pause()
                continue

            title = input("Enter case title: ")
            description = input("Enter case description: ")

            try:
                case = Case(case_id, title, description)

                if case_id in cases:
                    print("❌ A case with this ID already exists.")
                    pause()
                    continue

                cases[case_id] = case

                print()
                print("✅ Case created successfully!")

            except Exception as error:
                print(f"❌ {error}")

        # ---------------- VIEW CASE ----------------
        elif choice == "2":
            print("=" * 50)
            print("                 VIEW CASE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following case ID.")
                pause()
                continue

            case = cases[case_id]

            print()
            print("-" * 50)
            print(f"Case ID:      {case.case_id}")
            print(f"Title:        {case.title}")
            print(f"Description:  {case.description}")
            print(f"Status:       {case.status}")
            print(f"Created at:   {case.created_at}")
            print("-" * 50)

        # ---------------- LIST CASES ----------------
        elif choice == "3":
            print("=" * 50)
            print("                 LIST CASES")
            print("=" * 50)

            if not cases:
                print("📂 No cases found.")
                pause()
                continue

            for case in cases.values():
                print()
                print("-" * 50)
                print(f"Case ID:      {case.case_id}")
                print(f"Title:        {case.title}")
                print(f"Description:  {case.description}")
                print(f"Status:       {case.status}")
                print(f"Created at:   {case.created_at}")
                print("-" * 50)

        # ---------------- SEARCH CASES ----------------
        elif choice == "4":
            print("=" * 50)
            print("                SEARCH CASES")
            print("=" * 50)

            keyword = input("Enter keyword to search: ").strip()

            if not keyword:
                print("❌ Search keyword cannot be empty.")
                pause()
                continue

            found = False

            for case in cases.values():
                if case.matches_keyword(keyword):
                    print()
                    print("-" * 50)
                    print(f"Case ID:      {case.case_id}")
                    print(f"Title:        {case.title}")
                    print(f"Description:  {case.description}")
                    print(f"Status:       {case.status}")
                    print("-" * 50)
                    found = True

            if not found:
                print("🔍 No matching cases found.")

        # ---------------- CLOSE CASE ----------------
        elif choice == "5":
            print("=" * 50)
            print("                  CLOSE CASE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following case ID.")
                pause()
                continue

            cases[case_id].close()

            print()
            print("🔒 Case closed successfully!")

        # ---------------- REOPEN CASE ----------------
        elif choice == "6":
            print("=" * 50)
            print("                 REOPEN CASE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following case ID.")
                pause()
                continue

            cases[case_id].reopen()

            print()
            print("🔓 Case reopened successfully!")

        # ---------------- ADD CLUE ----------------
        elif choice == "7":
            print("=" * 50)
            print("                  ADD CLUE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following case ID.")
                pause()
                continue

            try:
                clue_id = int(input("Enter clue ID: "))
            except ValueError:
                print("❌ Invalid clue ID.")
                pause()
                continue

            clue_type = input("Enter clue type: ").strip().upper()
            clue_description = input("Enter clue description: ").strip()
            clue_location = input("Enter clue location: ").strip()
            clue_source = input("Enter clue source: ").strip()

            try:
                clue = Clue(
                    clue_id,
                    clue_type,
                    clue_description,
                    clue_location,
                    clue_source,
                )

                cases[case_id].add_clue(clue)

                print()
                print("✅ Clue added successfully!")

            except (DuplicateClueError, InvalidClueError) as error:
                print(f"❌ {error}")

        # ---------------- VIEW CLUE ----------------
        elif choice == "8":
            print("=" * 50)
            print("                  VIEW CLUE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            case = cases[case_id]

            if not case.clues:
                print("📂 No clues found for this case.")
                pause()
                continue

            try:
                clue_id = int(input("Enter clue ID: "))
            except ValueError:
                print("❌ Invalid clue ID.")
                pause()
                continue

            if clue_id not in case.clues:
                print("❌ No clue found with the following clue ID.")
                pause()
                continue

            clue = case.clues[clue_id]

            print()
            print("-" * 50)
            print(f"Clue ID:      {clue.clue_id}")
            print(f"Type:         {clue.clue_type}")
            print(f"Description:  {clue.description}")
            print(f"Location:     {clue.location}")
            print(f"Source:       {clue.source}")
            print(f"Verified:     {clue.verified}")
            print(f"Created at:   {clue.created_at}")
            print("-" * 50)

        # ---------------- VERIFY CLUE ----------------
        elif choice == "9":
            print("=" * 50)
            print("                VERIFY CLUE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            if not cases[case_id].clues:
                print("📂 No clues found for this case.")
                pause()
                continue

            try:
                clue_id = int(input("Enter clue ID: "))
            except ValueError:
                print("❌ Invalid clue ID.")
                pause()
                continue

            if clue_id not in cases[case_id].clues:
                print("❌ No clue found with the following clue ID.")
                pause()
                continue

            cases[case_id].clues[clue_id].verify()

            print()
            print("✅ Clue verified successfully!")

        # ---------------- UNVERIFY CLUE ----------------
        elif choice == "10":
            print("=" * 50)
            print("               UNVERIFY CLUE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            if not cases[case_id].clues:
                print("📂 No clues found for this case.")
                pause()
                continue

            try:
                clue_id = int(input("Enter clue ID: "))
            except ValueError:
                print("❌ Invalid clue ID.")
                pause()
                continue

            if clue_id not in cases[case_id].clues:
                print("❌ No clue found with the following clue ID.")
                pause()
                continue

            cases[case_id].clues[clue_id].unverify()

            print()
            print("↩️ Clue unverified successfully!")

        # ---------------- ADD WITNESS ----------------
        elif choice == "11":
            print("=" * 50)
            print("                ADD WITNESS")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            try:
                witness_id = int(input("Enter witness ID: "))
            except ValueError:
                print("❌ Invalid witness ID.")
                pause()
                continue

            name = input("Enter witness name: ").strip()
            statement = input("Enter witness statement: ").strip()

            age_input = input(
                "Enter witness age (press Enter to skip): "
            ).strip()

            contact = input(
                "Enter witness contact (press Enter to skip): "
            ).strip()

            try:
                age = int(age_input) if age_input else None
            except ValueError:
                print("❌ Invalid age.")
                pause()
                continue

            contact = contact if contact else None

            try:
                witness = Witness(
                    witness_id,
                    name,
                    statement,
                    age,
                    contact,
                )

                cases[case_id].add_witness(witness)

                print()
                print("✅ Witness added successfully!")

            except DuplicateWitnessError as error:
                print(f"❌ {error}")
            except Exception as error:
                print(f"❌ {error}")

        # ---------------- VIEW WITNESS ----------------
        elif choice == "12":
            print("=" * 50)
            print("                VIEW WITNESS")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            case = cases[case_id]

            if not case.witnesses:
                print("📂 No witnesses found for this case.")
                pause()
                continue

            try:
                witness_id = int(input("Enter witness ID: "))
            except ValueError:
                print("❌ Invalid witness ID.")
                pause()
                continue

            if witness_id not in case.witnesses:
                print("❌ No witness found with the following witness ID.")
                pause()
                continue

            witness = case.witnesses[witness_id]

            print()
            print("-" * 50)
            print(f"Witness ID:    {witness.witness_id}")
            print(f"Name:          {witness.name}")
            print(f"Statement:     {witness.statement}")
            print(f"Age:           {witness.age}")
            print(f"Contact:       {witness.contact}")
            print(f"Linked clues:  {witness.linked_clues}")
            print("-" * 50)

        # ---------------- UPDATE WITNESS STATEMENT ----------------
        elif choice == "13":
            print("=" * 50)
            print("          UPDATE WITNESS STATEMENT")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            if not cases[case_id].witnesses:
                print("📂 No witnesses found for this case.")
                pause()
                continue

            try:
                witness_id = int(input("Enter witness ID: "))
            except ValueError:
                print("❌ Invalid witness ID.")
                pause()
                continue

            if witness_id not in cases[case_id].witnesses:
                print("❌ No witness found with the following witness ID.")
                pause()
                continue

            new_statement = input("Enter new statement: ").strip()

            try:
                cases[case_id].witnesses[witness_id].update_statement(
                    new_statement
                )

                print()
                print("✅ Witness statement updated successfully!")

            except Exception as error:
                print(f"❌ {error}")

        # ---------------- LINK CLUE TO WITNESS ----------------
        elif choice == "14":
            print("=" * 50)
            print("             LINK CLUE TO WITNESS")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            case = cases[case_id]

            if not case.witnesses:
                print("📂 No witnesses found for this case.")
                pause()
                continue

            if not case.clues:
                print("📂 No clues found for this case.")
                pause()
                continue

            try:
                witness_id = int(input("Enter witness ID: "))
            except ValueError:
                print("❌ Invalid witness ID.")
                pause()
                continue

            if witness_id not in case.witnesses:
                print("❌ No witness found with the following witness ID.")
                pause()
                continue

            try:
                clue_id = int(input("Enter clue ID: "))
            except ValueError:
                print("❌ Invalid clue ID.")
                pause()
                continue

            if clue_id not in case.clues:
                print("❌ No clue found with the following clue ID.")
                pause()
                continue

            try:
                case.link_witness_to_clue(witness_id, clue_id)

                print()
                print("🔗 Clue linked to witness successfully!")

            except Exception as error:
                print(f"❌ {error}")

        # ---------------- UNLINK CLUE FROM WITNESS ----------------
        elif choice == "15":
            print("=" * 50)
            print("           UNLINK CLUE FROM WITNESS")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            case = cases[case_id]

            if not case.witnesses:
                print("📂 No witnesses found for this case.")
                pause()
                continue

            try:
                witness_id = int(input("Enter witness ID: "))
            except ValueError:
                print("❌ Invalid witness ID.")
                pause()
                continue

            if witness_id not in case.witnesses:
                print("❌ No witness found with the following witness ID.")
                pause()
                continue

            try:
                clue_id = int(input("Enter clue ID: "))
            except ValueError:
                print("❌ Invalid clue ID.")
                pause()
                continue

            witness = case.witnesses[witness_id]

            if clue_id not in witness.linked_clues:
                print("❌ This clue is not linked to the witness.")
                pause()
                continue

            witness.linked_clues.remove(clue_id)

            print()
            print("🔗 Clue unlinked from witness successfully!")

        # ---------------- ADD NOTE ----------------
        elif choice == "16":
            print("=" * 50)
            print("                  ADD NOTE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            try:
                note_id = int(input("Enter note ID: "))
            except ValueError:
                print("❌ Invalid note ID.")
                pause()
                continue

            content = input("Enter note content: ").strip()

            try:
                note = Note(note_id, content)
                cases[case_id].add_note(note)

                print()
                print("✅ Note added successfully!")

            except DuplicateNoteError as error:
                print(f"❌ {error}")
            except Exception as error:
                print(f"❌ {error}")

        # ---------------- VIEW NOTE ----------------
        elif choice == "17":
            print("=" * 50)
            print("                 VIEW NOTE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            case = cases[case_id]

            if not case.notes:
                print("📂 No notes found for this case.")
                pause()
                continue

            try:
                note_id = int(input("Enter note ID: "))
            except ValueError:
                print("❌ Invalid note ID.")
                pause()
                continue

            if note_id not in case.notes:
                print("❌ No note found with the following note ID.")
                pause()
                continue

            note = case.notes[note_id]

            print()
            print("-" * 50)
            print(f"Note ID:       {note.note_id}")
            print(f"Content:       {note.content}")
            print(f"Created at:    {note.created_at}")
            print("-" * 50)

        # ---------------- UPDATE NOTE ----------------
        elif choice == "18":
            print("=" * 50)
            print("                UPDATE NOTE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            case = cases[case_id]

            if not case.notes:
                print("📂 No notes found for this case.")
                pause()
                continue

            try:
                note_id = int(input("Enter note ID: "))
            except ValueError:
                print("❌ Invalid note ID.")
                pause()
                continue

            if note_id not in case.notes:
                print("❌ No note found with the following note ID.")
                pause()
                continue

            new_content = input("Enter new note content: ").strip()

            if not new_content:
                print("❌ Note content cannot be empty.")
                pause()
                continue

            case.notes[note_id].content = new_content

            print()
            print("✅ Note updated successfully!")

        # ---------------- DELETE NOTE ----------------
        elif choice == "19":
            print("=" * 50)
            print("                DELETE NOTE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            case = cases[case_id]

            if not case.notes:
                print("📂 No notes found for this case.")
                pause()
                continue

            try:
                note_id = int(input("Enter note ID: "))
            except ValueError:
                print("❌ Invalid note ID.")
                pause()
                continue

            if note_id not in case.notes:
                print("❌ No note found with the following note ID.")
                pause()
                continue

            del case.notes[note_id]

            print()
            print("🗑️ Note deleted successfully!")

        # ---------------- CASE STATISTICS ----------------
        elif choice == "20":
            print("=" * 50)
            print("             CASE STATISTICS")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            case = cases[case_id]

            total_clues = case.get_total_clues()
            verified_clues = case.get_verified_clue_count()
            unverified_clues = total_clues - verified_clues
            total_witnesses = len(case.witnesses)
            total_notes = len(case.notes)
            linked_clues = sum(
                len(witness.linked_clues)
                for witness in case.witnesses.values()
            )

            print()
            print("-" * 50)
            print(f"Case ID:              {case.case_id}")
            print(f"Title:                {case.title}")
            print(f"Status:               {case.status}")
            print(f"Total clues:          {total_clues}")
            print(f"Verified clues:       {verified_clues}")
            print(f"Unverified clues:     {unverified_clues}")
            print(f"Total witnesses:      {total_witnesses}")
            print(f"Total notes:          {total_notes}")
            print(f"Linked clue records:  {linked_clues}")
            print("-" * 50)

        # ---------------- SAVE CASE ----------------
        elif choice == "21":
            print("=" * 50)
            print("                  SAVE CASE")
            print("=" * 50)

            try:
                case_id = int(input("Enter case ID: "))
            except ValueError:
                print("❌ Invalid case ID.")
                pause()
                continue

            if case_id not in cases:
                print("❌ No case found with the following ID.")
                pause()
                continue

            file_name = input(
                "Enter file name (without .json): "
            ).strip()

            if not file_name:
                print("❌ File name cannot be empty.")
                pause()
                continue

            if not file_name.lower().endswith(".json"):
                file_name += ".json"

            try:
                save_case(cases[case_id], file_name)

                print()
                print("💾 Case saved successfully!")

            except (OSError, ValueError, TypeError) as error:
                print(f"❌ Could not save case: {error}")

        # ---------------- LOAD CASE ----------------
        elif choice == "22":
            print("=" * 50)
            print("                  LOAD CASE")
            print("=" * 50)

            file_name = input(
                "Enter file name (without .json): "
            ).strip()

            if not file_name:
                print("❌ File name cannot be empty.")
                pause()
                continue

            if not file_name.lower().endswith(".json"):
                file_name += ".json"

            try:
                loaded_case = load_case(file_name)
                cases[loaded_case.case_id] = loaded_case

                print()
                print(
                    f"📂 Case #{loaded_case.case_id} loaded successfully!"
                )

            except (
                CaseFileNotFoundError,
                CorruptedOrInvalidFileError,
                OSError,
                ValueError,
                TypeError,
            ) as error:
                print(f"❌ Could not load case: {error}")

        # ---------------- EXIT ----------------
        elif choice == "23":
            print("=" * 50)
            print("              EXITING CASEFILE")
            print("=" * 50)
            print("👋 Goodbye, detective!")
            break

        # ---------------- INVALID CHOICE ----------------
        else:
            print("❌ Invalid choice. Please select a valid option.")

        pause()


if __name__ == "__main__":
    args = parse_arguments()
    auth = Auth()

    if args.set_password:
        password = getpass("Password: ")

        try:
            auth.set_password(password)
            print("Password set successfully!")

        except PasswordAlreadySetError:
            print("A password has already been set.")

        except PasswordTooShortError:
            print("Password must be at least 8 characters long.")

        except InvalidPasswordError as error:
            print(error)

    elif args.login:
        password = getpass("Password: ")

        try:
            auth.verify_password(password)
            print("Login successful!")
            cli()

        except NoPasswordSetError:
            print("No password has been set.")

        except InvalidPasswordError:
            print("Login failed!")

    elif args.change_password:
        current_password = getpass("Current password: ")

        try:
            auth.verify_password(current_password)

        except NoPasswordSetError:
            print("No password has been set.")

        except InvalidPasswordError:
            print("Password cannot be verified.")

        else:
            new_password = getpass("Enter new password: ")

            try:
                auth.change_password(
                    current_password,
                    new_password,
                )

                print("Password changed successfully!")

            except PasswordTooShortError:
                print("Password must be at least 8 characters long.")

            except InvalidPasswordError as error:
                print(error)

    elif args.remove_password:
        password = getpass("Password: ")

        try:
            auth.remove_password(password)
            print("Password removed successfully!")

        except NoPasswordSetError:
            print("No password has been set.")

        except InvalidPasswordError:
            print("Password cannot be verified.")

    else:
        print("Authentication required.")
        print()
        print(
            "Use --login, --set-password, --change-password, "
            "or --remove-password."
        )
        print("For help, run 'python main.py --help'.")
