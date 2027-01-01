print('')
print('‖‖‖‖‖‖‖‖‖‖¤¤¤¤¤¤¤¤===Holiday Planner===¤¤¤¤¤¤¤¤‖‖‖‖‖‖‖‖‖‖')
print('')

print('Please pick your holiday plan?????')
print("[1]Cox's Bazar")
print("[2]Shrimangal Tea Garden")
print('')

choice = int(input('Choose [1],[2]'))

if choice ==1:
    print('Pick your holiday activity!!')
    print('')
    print('[1]Swimming')
    print('[2]Photoshooting')
    print('')

    ch1 = int(input('Pick your activity [1],[2]'))

    if ch1==1:
        print('You picked:Swimming')
        print('Best time:Morning')
        print('Remember:Sunscream')

    elif ch1==2:
        print('You picked:Photoshooting')
        print('Best time:Afternoon')
        print('Remember:Camera')
    else:
        print('You picked wrong options')
elif choice==2:
    print('Pick your holiday activity!!')
    print('')
    print('[1]Visiting tea garden')
    print('[2]Make a picnic')
    print('')

    ch2 = int(input('Pick your activity [1],[2]'))

    if ch2==1:
        print('You picked:Visiting tea garden')
        print('Best time:Morning')
        print('Remember:Hat')

    elif ch2==2:
        print('You picked:Make a picnic')
        print('Best time:Morning')
        print('Remember:Snacks')
    else:
        print('You picked wrong options')