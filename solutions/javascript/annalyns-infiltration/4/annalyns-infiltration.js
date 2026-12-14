

let knightIsAwake = false;
let archerIsAwake = true;
let prisonerIsAwake = false;

export function canExecuteFastAttack(knightIsAwake) {
  return !knightIsAwake;

}


export function canSpy(knightIsAwake, archerIsAwake, prisonerIsAwake) {
  return knightIsAwake || archerIsAwake || prisonerIsAwake;
}


export function canSignalPrisoner(archerIsAwake, prisonerIsAwake) {
  return !archerIsAwake && prisonerIsAwake;
}

let petDogIsPresent = true;

export function canFreePrisoner(
  knightIsAwake,
  archerIsAwake,
  prisonerIsAwake,
  petDogIsPresent,
) {
  return (
   (!archerIsAwake && petDogIsPresent ) ||

   (!archerIsAwake && !knightIsAwake && prisonerIsAwake)
    );
  }