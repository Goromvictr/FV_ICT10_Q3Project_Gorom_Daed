from unittest import result

from pyscript import document, window

def checkTeam(): # Function to check team assignment and eligibility
    gradeLevel = document.getElementById('gradeLevel').value
    selectedSection = document.getElementById('selectSection').value
    resultDiv = document.getElementById('result')
    registered = document.getElementById('registered').checked
    medicalCert = document.getElementById('medicalCert').checked

    if not gradeLevel or not selectedSection: # Check if grade level and section are selected
        resultDiv.innerHTML = 'Please select both a grade level and section and make sure to tick the boxes.'
        return

    # Extract grade number from "Grade X" format
    gradeNum = gradeLevel.split()[1]
    
    # Create combined key for matching
    gradeSection = gradeNum + ' ' + selectedSection

    # Determine assigned team based on grade level and section
    assignedTeamOne = 'Yellow Tigers' if gradeSection in ['7 Ruby', '8 Emerald', '9 Sapphire', '10 Sapphire', '11 Luna'] else 'No Team Assigned' # Yellow Tigers
    assignedTeamTwo = 'Red Bulldogs' if gradeSection in ['7 Sapphire', '8 Ruby', '9 Topaz', '10 Emerald', '12 Tinio'] else 'No Team Assigned' # Red Bulldogs
    assignedTeamThree = 'Blue Bears' if gradeSection in ['7 Emerald', '8 Topaz', '8 Jade', '9 Ruby', '10 Topaz', '12 Jose'] else 'No Team Assigned' # Blue Bears
    assignedTeamFour = 'Green Hornets' if gradeSection in ['7 Topaz', '8 Sapphire', '9 Jade', '9 Emerald', '10 Ruby', '11 Amorsolo'] else 'No Team Assigned' # Green Hornets

    # Assign the first team that is not "No Team Assigned"
    if assignedTeamOne != 'No Team Assigned': # Yellow Tigers
        assignedTeam = assignedTeamOne
        resultDiv.style.color = "#FEF102" # Set result text color to black for Yellow Tigers
    elif assignedTeamTwo != 'No Team Assigned': # Red Bulldogs
        assignedTeam = assignedTeamTwo
        resultDiv.style.color = '#FE0000' # Set result text color to red for Red Bulldogs
    elif assignedTeamThree != 'No Team Assigned': # Blue Bears
        assignedTeam = assignedTeamThree
        resultDiv.style.color = '#0000FE' # Set result text color to blue for Blue Bears
    elif assignedTeamFour != 'No Team Assigned': # Green Hornets
        assignedTeam = assignedTeamFour
        resultDiv.style.color = '#00FE00' # Set result text color to green for Green Hornets
    else:
        assignedTeam = 'No Team Assigned' # Default case if no team matches

    # Determine eligibility and display result
    if registered and medicalCert:
        resultDiv.innerHTML = f'{gradeLevel} {selectedSection}: You are fully eligible to participate. Your assigned team is {assignedTeam}.' # Both registered and has medical certificate
    elif registered:
        resultDiv.innerHTML = f'{gradeLevel} {selectedSection}: You are registered but you don\'t have a medical certificate.' # Only registered
    elif medicalCert:
        resultDiv.innerHTML = f'{gradeLevel} {selectedSection}: You have a medical certificate but you are not registered.' # Only has medical certificate
    else:
        resultDiv.innerHTML = 'You are not eligible to participate. Missing registration and medical certificate.' # Neither registered nor has medical certificate

    resultDiv.style.fontWeight = 'bold' # Make the result text bold

def clearStatus(): # Function to clear all inputs and results
    document.getElementById('registered').checked = False
    document.getElementById('medicalCert').checked = False
    document.getElementById('gradeLevel').value = ''
    document.getElementById('selectSection').value = ''
    document.getElementById('result').innerHTML = ''

# Expose functions to global scope for onclick handlers
window.checkTeamStatus = checkTeam
window.clearStatus = clearStatus